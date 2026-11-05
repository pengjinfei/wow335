"""Compile the real chat loop/identity expression against small dependency fakes."""

from pathlib import Path
import re
import os
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[4]
MODULE = ROOT / "azerothcore-wotlk/modules/mod-playerbots"
current = (MODULE / "src/Bot/PlayerbotAI.cpp").read_text()
baseline = subprocess.run(
    ["git", "-C", str(MODULE), "show", "e0f7c0e0:src/Bot/PlayerbotAI.cpp"],
    capture_output=True, text=True, check=True,
).stdout


def loop(source):
    start = source.index("for (auto it = chatReplies.begin();")
    opening = source.index("{", start)
    depth = 0
    for end in range(opening, len(source)):
        depth += (source[end] == "{") - (source[end] == "}")
        if depth == 0:
            return source[start:end + 1]
    raise AssertionError("Unclosed chat loop")


identity = re.search(r"bool const isFromBot = (.*?);", current, re.S).group(1)
old_identity = re.search(r"isFromFreeBot = (sPlayerbotAIConfig.*?);", baseline, re.S).group(1)
code = r'''
#include <cassert>
#include <cstdint>
#include <ctime>
#include <iostream>
#include <list>
#include <string>
using uint32 = uint32_t;
#define LOG_INFO(...) ((void)0)
uint32 getMSTime() { return 0; }
uint32 getMSTimeDiff(uint32 a, uint32 b) { return b - a; }
struct Player { bool ai; bool self; };
bool IsRealPlayer(Player* p) { return p && !p->ai; }
bool IsSelfBot(Player* p) { return p && p->ai && p->self; }
struct Config {
    bool random = false;
    bool IsInRandomAccountList(uint32) const { return random; }
} sPlayerbotAIConfig;
struct Reply {
    time_t m_time = 0;
    uint32 m_type = 0, m_guid1 = 0;
    std::string m_msg, m_chanName, m_name;
};
std::list<Reply>* active;
uint32 calls;
bool reentrant;
struct ChatReplyAction {
    template<class... Args> static void ChatReplyDo(Args&&...) {
        ++calls;
        if (reentrant && calls <= 10000) active->push_back(Reply{});
    }
};
bool isBot(Player* sender, bool random) {
    uint32 accountId = 0;
    sPlayerbotAIConfig.random = random;
    return CURRENT_IDENTITY;
}
bool wasBot(Player* sender, bool random) {
    uint32 accountId = 0;
    sPlayerbotAIConfig.random = random;
    return OLD_IDENTITY;
}
void oldDrain(std::list<Reply>& chatReplies) {
    void* bot = nullptr;
    OLD_LOOP
}
void newDrain(std::list<Reply>& chatReplies) {
    void* bot = nullptr;
    uint32 chatStart = 0, chatProcessed = 0;
    size_t chatInitial = chatReplies.size();
    NEW_LOOP
}
int main() {
    Player real{false, false}, headless{true, false}, self{true, true};
    assert(!isBot(&real, false));
    assert(isBot(&headless, false));
    assert(!wasBot(&headless, false));
    assert(!isBot(&self, false));
    assert(!isBot(nullptr, false));
    assert(isBot(nullptr, true));
    assert(isBot(&real, true) == wasBot(&real, true));
    std::list<Reply> oldQueue(10000), newQueue(10000);
    active = &oldQueue; calls = 0; reentrant = true;
    oldDrain(oldQueue);
    uint32 oldCalls = calls;
    assert(oldCalls == 20000 && oldQueue.empty());
    active = &newQueue; calls = 0;
    newDrain(newQueue);
    assert(calls == 1 && newQueue.size() == 10000);
    Reply future; future.m_time = time(nullptr) + 86400;
    std::list<Reply> mixed{future, Reply{}};
    active = &mixed; calls = 0; reentrant = false;
    newDrain(mixed);
    assert(calls == 1 && mixed.size() == 1 && mixed.front().m_time > time(nullptr));
    calls = 0; newDrain(mixed); assert(calls == 0 && mixed.size() == 1);
    mixed.clear(); newDrain(mixed); assert(calls == 0);
    std::cout << "PASS: headless bot cooldown identity; real/selfbot preserved; "
              << "reentrant backlog " << oldCalls << " -> 1 reply per update; future/empty queues\n";
}
'''
for token, value in {
    "CURRENT_IDENTITY": identity, "OLD_IDENTITY": old_identity,
    "OLD_LOOP": loop(baseline), "NEW_LOOP": loop(current),
}.items():
    code = code.replace(token, value)

with tempfile.TemporaryDirectory(prefix="wow335-chat-check-") as directory:
    source = Path(directory) / "check.cpp"
    binary = Path(directory) / "check"
    source.write_text(code)
    env = os.environ.copy()
    sdk = Path("/Library/Developer/CommandLineTools/SDKs/MacOSX26.sdk")
    if sdk.exists():
        env["SDKROOT"] = str(sdk)
    subprocess.run(["clang++", "-std=c++20", "-O2", str(source), "-o", str(binary)], check=True, env=env)
    subprocess.run([str(binary)], check=True, timeout=5)
