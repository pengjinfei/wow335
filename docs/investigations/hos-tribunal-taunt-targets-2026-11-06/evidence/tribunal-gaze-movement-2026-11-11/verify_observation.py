"""Check that the diagnostic additions preserve the archived control flow."""

import gzip
import re
from pathlib import Path


BASE = Path(__file__).resolve().parent
ROOT = next(p for p in BASE.parents if (p / "azerothcore-wotlk/modules").is_dir())
NON_CODE = re.compile(r'//[^\n]*|/\*.*?\*/|"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'', re.S)


def mask(text):
    return NON_CODE.sub(lambda m: " " * len(m[0]), text)


def closing(text, start, left="(", right=")"):
    depth = 0
    for i in range(start, len(text)):
        depth += (text[i] == left) - (text[i] == right)
        if depth == 0:
            return i
    raise AssertionError("Unbalanced C++ expression")


def remove_calls(text, name):
    while match := re.search(r"\b" + name + r"\(", mask(text)):
        end = closing(mask(text), match.end() - 1) + 1
        assert text[end:].lstrip().startswith(";")
        end = text.index(";", end) + 1
        text = text[:match.start()] + text[end:]
    return text


def remove_block(text, marker):
    start = text.index(marker)
    begin = mask(text).index("{", start)
    end = closing(mask(text), begin, "{", "}") + 1
    if text[end:end + 1] == ";":
        end += 1
    return text[:start] + text[end:]


def body(text, marker):
    begin = mask(text).index("{", text.index(marker))
    return text[begin:closing(mask(text), begin, "{", "}") + 1]


def tokens(text):
    return re.findall(r'"(?:\\.|[^"\\])*"|\w+|[^\s]', re.sub(r"//[^\n]*|/\*.*?\*/", "", text, flags=re.S))


def main():
    paths = {
        "MovementActions.cpp": "mod-playerbots/src/Ai/Base/Actions/MovementActions.cpp",
        "HoSActions.cpp": "mod-playerbots/src/Ai/Dungeon/HoS/HoSActions.cpp",
        "CombatEventBus.cpp": "mod-raidtest/src/Observer/CombatEventBus.cpp",
    }
    for filename, relative in paths.items():
        before = gzip.open(BASE / (filename + ".before.gz"), "rt").read()
        after = (ROOT / "azerothcore-wotlk/modules" / relative).read_text()
        for text in [after]:
            for match in re.finditer(r"\bLOG_TRACE\(", mask(text)):
                begin = match.end() - 1
                end = closing(mask(text), begin)
                call = text[begin + 1:end]
                if not any(tag in call for tag in ["tribunal-move", "tribunal-gaze"]):
                    continue
                clean = mask(call)
                depth = 0
                commas = []
                for i, char in enumerate(clean):
                    depth += char in "([{"
                    depth -= char in ")]}"
                    if char == "," and depth == 0:
                        commas.append(i)
                literals = re.findall(r'"((?:\\.|[^"\\])*)"', call[:commas[1]])
                fields = re.findall(r"\{[^{}]*\}", "".join(literals[1:]))
                assert len(fields) == len(commas) - 1, (filename, fields, commas)

        before = remove_calls(before, "LOG_TRACE")
        after = remove_calls(after, "LOG_TRACE")
        if filename == "MovementActions.cpp":
            after = remove_block(after, "void LogTribunalMove(")
            after = remove_calls(after, "LogTribunalMove")
            after = remove_block(after, "auto const accept =")
            after = re.sub(r'\(StepTowardsNavmesh\(x, y, z\) && accept\("[^"]+", z\)\)',
                           "StepTowardsNavmesh(x, y, z)", after)
            after = re.sub(r'return accept\("[^"]+", \w+\);', "return true;", after)
            after = remove_block(after, "auto const traceCandidate =")
            after = remove_calls(after, "traceCandidate")
            after = after.replace("uint32 candidate = 0;", "")
            markers = ["bool MovementAction::MoveTo(uint32", "bool MovementAction::MoveAway("]
        elif filename == "HoSActions.cpp":
            after = after.replace("uint32 const started = getMSTime();", "")
            after = re.sub(r"if \(!gaze\)\s*\{\s*return false;\s*\}", "if (!gaze) return false;", after)
            after = re.sub(r"bool const moved = ([^;]+);\s*return moved;", r"return \1;", after)
            markers = ["bool TribunalFleeSearingGazeAction::Execute("]
        else:
            after = remove_block(after, "if (victim->GetMapId() == MAP_HALLS_OF_STONE")
            markers = ["void RaidTestUnitScript::OnDamage("]
        for marker in markers:
            assert tokens(body(before, marker)) == tokens(body(after, marker)), marker
            print("unchanged behavior:", marker)
    print("TRACE placeholder counts match their arguments")


if __name__ == "__main__":
    main()
