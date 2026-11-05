"""Check the actual cached Get/RefGet bodies: equal refresh, no vector copy for RefGet."""
from pathlib import Path
import os
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[4]
source = (ROOT / 'azerothcore-wotlk/modules/mod-playerbots/src/Bot/Engine/Value/Value.h').read_text()


def method(signature):
    start = source.index(signature, source.index('class CalculatedValue'))
    opening = source.index('{', start)
    depth = 0
    for end in range(opening, len(source)):
        depth += (source[end] == '{') - (source[end] == '}')
        if not depth:
            return source[start:end + 1].replace(' override', '')
    raise AssertionError(signature)


code = r'''
#include <cassert>
#include <ctime>
#include <iostream>
#include <vector>
unsigned nowMs = 100;
unsigned getMSTime() { return nowMs; }
struct PerfMonitorScope { explicit PerfMonitorScope(void*) {} };
struct CountedVector : std::vector<int> {
    using std::vector<int>::vector;
    inline static unsigned copies = 0;
    CountedVector() = default;
    CountedVector(CountedVector const& other) : std::vector<int>(other) { ++copies; }
    CountedVector& operator=(CountedVector const& other) {
        std::vector<int>::operator=(other); ++copies; return *this;
    }
    CountedVector(CountedVector&&) = default;
    CountedVector& operator=(CountedVector&&) = default;
};
template<class T> struct Cache {
    unsigned checkInterval = 1000, lastCheckTime = 0, calculations = 0;
    unsigned desiredSize = 3;
    T value;
    T Calculate() { ++calculations; return T(desiredSize, 1); }
    void* GetPerfData() { return nullptr; }
    GET_BODY
    REF_BODY
};
int main() {
    Cache<CountedVector> byValue, byRef;
    unsigned valueCopies = 0, refCopies = 0;
    for (unsigned time : {100u, 101u, 1099u, 1100u, 1101u, 2100u}) {
        nowMs = time;
        byValue.desiredSize = byRef.desiredSize = time >= 1100 ? 0 : 3;
        CountedVector::copies = 0;
        bool a = byValue.Get().empty();
        valueCopies += CountedVector::copies;
        CountedVector::copies = 0;
        bool b = byRef.RefGet().empty();
        refCopies += CountedVector::copies;
        assert(a == b);
        assert(byValue.lastCheckTime == byRef.lastCheckTime);
        assert(byValue.calculations == byRef.calculations);
        assert(byValue.value == byRef.value);
    }
    assert(valueCopies == 6 && refCopies == 0);
    // The immediate-refresh branch must also retain identical values and calculation counts.
    byValue.checkInterval = byRef.checkInterval = 1;
    byValue.desiredSize = byRef.desiredSize = 2;
    assert(byValue.Get().empty() == byRef.RefGet().empty());
    assert(byValue.calculations == byRef.calculations);
    std::cout << "PASS: actual Get/RefGet refresh and empty results match; 6 vector copies -> 0\n";
}
'''
code = code.replace('GET_BODY', method('T Get() override'))
code = code.replace('REF_BODY', method('T& RefGet() override'))
with tempfile.TemporaryDirectory(prefix='wow335-cache-ref-') as directory:
    cpp, binary = Path(directory) / 'check.cpp', Path(directory) / 'check'
    cpp.write_text(code)
    env = os.environ.copy()
    env['SDKROOT'] = '/Library/Developer/CommandLineTools/SDKs/MacOSX26.sdk'
    subprocess.run(['clang++', '-std=c++20', '-O2', str(cpp), '-o', str(binary)], check=True, env=env)
    subprocess.run([str(binary)], check=True, timeout=5)
