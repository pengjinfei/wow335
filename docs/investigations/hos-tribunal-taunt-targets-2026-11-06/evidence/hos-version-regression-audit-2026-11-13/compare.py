"""Reconstruct hash-verified A4/B3/C1 sources in this evidence directory, never in a product checkout."""

import difflib
import hashlib
import json
from pathlib import Path
import re
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "docs/START-HERE.md").exists())
BASE = HERE.parent
COHORTS = {
    "A4": ("recall-self-full-2026-11-10", "n1-inputs.json"),
    "B3": ("hos-original-full-2026-11-13", "inputs.json"),
    "C1": ("hos-pickup-original-full-2026-11-13", "inputs.json"),
}
REPOS = {
    "playerbots": ROOT / "azerothcore-wotlk/modules/mod-playerbots",
    "raidtest": ROOT / "azerothcore-wotlk/modules/mod-raidtest",
    "core": ROOT / "azerothcore-wotlk",
}
INPUTS = {}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read(path):
    data = path.read_bytes()
    INPUTS[str(path.relative_to(ROOT))] = sha(data)
    return data


def identify(path):
    for label, repo in REPOS.items():
        try:
            relative = Path(path).relative_to(repo.relative_to(ROOT))
        except ValueError:
            continue
        assert not relative.is_absolute() and ".." not in relative.parts
        return label, relative
    raise AssertionError(path)


def head(path):
    label, relative = identify(path)
    result = subprocess.run(
        ["git", "show", f"HEAD:{relative}"], cwd=REPOS[label], capture_output=True
    )
    if result.returncode:
        assert (
            b"does not exist" in result.stderr
            or b"exists on disk, but not in" in result.stderr
        )
        return None
    return result.stdout


def snapshot(version, path):
    label, relative = identify(path)
    return HERE / "versions" / version / label / relative


def put(version, path, data):
    dest = snapshot(version, path)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)


def patch(version, repo, path, reverse=False):
    data = read(path)
    for name in re.findall(rb"^\+\+\+ b/(.+)$", data, re.M):
        relative = Path(name.decode())
        assert not relative.is_absolute() and ".." not in relative.parts
    command = ["patch", "-p1", "--batch", "--fuzz=0", "-i", str(path)]
    if reverse:
        command.append("-R")
    result = subprocess.run(
        command, cwd=HERE / "versions" / version / repo, capture_output=True, text=True
    )
    assert result.returncode == 0, result.stdout + result.stderr


def differences(left, right, paths):
    result, text = [], []
    for path in paths:
        a, b = snapshot(left, path), snapshot(right, path)
        old, new = (
            a.read_bytes() if a.exists() else b"",
            b.read_bytes() if b.exists() else b"",
        )
        if old == new:
            continue
        label, relative = identify(path)
        diff = list(
            difflib.unified_diff(
                old.decode().splitlines(True),
                new.decode().splitlines(True),
                fromfile=f"{left}/{label}/{relative}" if a.exists() else "/dev/null",
                tofile=f"{right}/{label}/{relative}" if b.exists() else "/dev/null",
            )
        )
        text.extend(diff)
        result.append(
            dict(
                path=path,
                before_sha256=sha(old) if a.exists() else None,
                after_sha256=sha(new) if b.exists() else None,
                added=sum(
                    line.startswith("+") and not line.startswith("+++") for line in diff
                ),
                removed=sum(
                    line.startswith("-") and not line.startswith("---") for line in diff
                ),
            )
        )
    (HERE / f"{left}-to-{right}.diff").write_text("".join(text))
    return result


def main():
    versions = {
        name: json.loads(read(BASE / folder / filename))
        for name, (folder, filename) in COHORTS.items()
    }
    paths = sorted(
        {
            p
            for v in versions.values()
            for p in v["sha256"]
            if p.endswith((".cpp", ".h", ".route"))
        }
    )
    for path in paths:
        expected = versions["C1"]["sha256"][path]
        data = read(ROOT / path)
        assert sha(data) == expected
        put("C1", path, data)
        put("B3", path, data)
        original = head(path)
        if original is not None:
            put("A4", path, original)
    patch("A4", "playerbots", BASE / "h2/playerbots.diff")
    generic = "azerothcore-wotlk/modules/mod-playerbots/src/Ai/Base/Actions/GenericSpellActions.cpp"
    put(
        "A4",
        generic,
        read(
            BASE
            / "tribunal-consecration-position-2026-11-11/before-GenericSpellActions.cpp"
        ),
    )
    shaman = "azerothcore-wotlk/modules/mod-playerbots/src/Ai/Class/Shaman/ShamanTriggers.cpp"
    put("A4", shaman, read(ROOT / shaman))
    patch("A4", "raidtest", BASE / "krystallus-probe/raidtest-probe.diff")
    patch(
        "B3",
        "playerbots",
        BASE / "tribunal-pickup-action-2026-11-13/candidate.diff",
        reverse=True,
    )
    patch(
        "B3",
        "playerbots",
        BASE / "tribunal-hor-useful-2026-11-13/candidate.diff",
        reverse=True,
    )
    provenance = {}
    for name, meta in versions.items():
        explicit = {p: h for p, h in meta["sha256"].items() if p in paths}
        assert all(
            sha(snapshot(name, p).read_bytes()) == h for p, h in explicit.items()
        )
        inferred = sorted(set(paths) - explicit.keys())
        for path in inferred:
            label, relative = identify(path)
            repo_name = {
                "playerbots": "mod-playerbots",
                "raidtest": "mod-raidtest",
                "core": "core",
            }[label]
            dirty = {
                line.split(maxsplit=1)[1]
                for line in meta["repositories"][repo_name]["tracked_changes"]
            }
            assert str(relative) not in dirty, (
                f"No archived bytes for dirty source: {path}"
            )
        provenance[name] = dict(
            explicit_source_fingerprints_matched=len(explicit),
            all_comparison_paths=len(paths),
            clean_HEAD_or_absent_inferred_paths=inferred,
            files={
                p: (
                    sha(snapshot(name, p).read_bytes())
                    if snapshot(name, p).exists()
                    else None
                )
                for p in paths
            },
        )
    assert provenance["A4"]["explicit_source_fingerprints_matched"] == 15
    assert provenance["B3"]["explicit_source_fingerprints_matched"] == 24
    assert provenance["C1"]["explicit_source_fingerprints_matched"] == 24
    # A4 additional clean tracked files use the unchanged product HEAD, checked against its recorded dirty list.
    old_repos = versions["A4"]["repositories"]
    assert all(
        subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=repo, text=True
        ).strip()
        == old_repos[
            {
                "playerbots": "mod-playerbots",
                "raidtest": "mod-raidtest",
                "core": "core",
            }[label]
        ]["head"]
        for label, repo in REPOS.items()
    )
    changes = {
        f"{a}-to-{b}": differences(a, b, paths)
        for a, b in [("A4", "B3"), ("B3", "C1"), ("C1", "A4")]
    }
    assert len(changes["B3-to-C1"]) == 9
    assert sum(row["added"] for row in changes["B3-to-C1"]) == 78
    route = "azerothcore-wotlk/modules/mod-playerbots/data/dungeon-routes/599-halls-of-stone.route"
    assert snapshot("A4", route).read_text() == snapshot(
        "B3", route
    ).read_text().replace(" wait_boss_active=2", "")
    configs = {}
    for a, b in [("A4", "B3"), ("B3", "C1")]:
        first, second = (versions[n]["sha256"] for n in (a, b))
        common = sorted(p for p in first.keys() & second.keys() if "/env/" in p)
        configs[f"{a}-to-{b}"] = dict(
            common=len(common), changed=[p for p in common if first[p] != second[p]]
        )
        assert not configs[f"{a}-to-{b}"]["changed"]
    roster_reference = None
    outcomes, rosters = {}, {}
    for name, (folder, _) in COHORTS.items():
        analysis = json.loads(read(BASE / folder / "analysis.json"))
        rows = (
            [row["summary"] for row in analysis]
            if isinstance(analysis, list)
            else analysis["results"]
        )
        outcomes[name] = []
        fingerprints = {}
        for row in rows:
            terminal = row["terminal_row"].split("\t")
            assert row["closed"] and row["scenario"] == "heroic-hos-run-h5g"
            assert (
                terminal[3] == row["result"] and int(terminal[4]) == row["duration_ms"]
            )
            outcomes[name].append(
                {key: row[key] for key in ("realm", "run", "result", "duration_ms")}
            )
        if name == "A4":
            snapshots = json.loads(read(BASE / folder / "roster-audit.json"))
            for row in snapshots:
                assert row["baseline_match"] and not row["errors"]
                fingerprints[f"{row['realm']}/{row['spec']}"] = row["fingerprint"]
        else:
            for realm in range(1, 6):
                audit = json.loads(
                    read(BASE / folder / f"realm{realm}/roster-audit.json")
                )
                for row in audit["snapshots"]:
                    assert not row["errors"]
                    fingerprints[f"{realm}/{row['spec']}"] = row["fingerprint"]
        assert len(fingerprints) == 25
        if roster_reference is None:
            roster_reference = fingerprints
        assert fingerprints == roster_reference
        rosters[name] = dict(snapshots=25, same_realm_spec_fingerprints_match_A4=True)
    assert [
        sum(row["result"] == "kill" for row in outcomes[name]) for name in COHORTS
    ] == [4, 3, 1]
    binaries = {
        "A4": "ws-hos-recall-self-target-1109",
        "B3": "ws-hos-healer-smash-1112",
        "C1": "ws-hos-pickup-1113",
    }
    binary_data = {}
    for name, filename in binaries.items():
        path = ROOT / "azerothcore-wotlk/var/bin" / filename
        if name == "B3":
            frozen = json.loads(
                read(
                    BASE
                    / "tribunal-healer-smash-2026-11-12/brann-checkpoint/frozen-inputs.json"
                )
            )
            expected = frozen["sha256"][str(path.relative_to(ROOT))]
        else:
            expected = versions[name]["sha256"][str(path.relative_to(ROOT))]
        assert sha(path.read_bytes()) == expected
        binary_data[name] = dict(
            path=str(path.relative_to(ROOT)), sha256=expected, exists=True
        )
    read(Path(__file__))
    for filename, value in [
        ("source-provenance.json", provenance),
        ("changes.json", changes),
        ("configs.json", configs),
        ("binaries.json", binary_data),
        ("outcomes.json", outcomes),
        ("rosters.json", rosters),
        ("inputs.json", INPUTS),
    ]:
        (HERE / filename).write_text(
            json.dumps(value, ensure_ascii=False, indent=2) + "\n"
        )
    print(
        json.dumps(
            dict(
                source_provenance={
                    n: v["explicit_source_fingerprints_matched"]
                    for n, v in provenance.items()
                },
                changed_file_counts={n: len(v) for n, v in changes.items()},
                configs=configs,
            )
        )
    )


if __name__ == "__main__":
    assert (
        identify(
            "azerothcore-wotlk/modules/mod-playerbots/src/Ai/Dungeon/HoS/HoSActions.cpp"
        )[0]
        == "playerbots"
    )
    assert (
        identify("azerothcore-wotlk/src/server/game/Movement/MotionMaster.cpp")[0]
        == "core"
    )
    main()
