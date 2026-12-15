p = "src/Ai/Dungeon/HoL/HoLActions.cpp"
s = open(p).read()
old = """    if (outside)
        std::sort(leashed.begin(), leashed.end(),
                  [](Candidate const& a, Candidate const& b) { return a.leash < b.leash; });
    else
        std::sort(leashed.begin(), leashed.end(),
                  [](Candidate const& a, Candidate const& b) { return a.score > b.score; });
    std::sort(free.begin(), free.end(), [](Candidate const& a, Candidate const& b) { return a.score > b.score; });"""
new = """    // Steps 14 yd or more off every Spark are equally safe; of those the one nearest the centre. Taking the farthest
    // step every time ran the kiter to the hall's edge (the north wall, or the margin of the idle packs south), 43-55 yd
    // from the healer, where it could only dodge sideways and the Sparks closed in: two deaths with no heal landing
    // (hol-run-2026-12-14 b15 realm 4, b17 realm 1). Players circle the healer instead.
    auto const safer = [](Candidate const& a, Candidate const& b)
    {
        float const sa = std::min(a.score, SPARK_KEEP_AWAY), sb = std::min(b.score, SPARK_KEEP_AWAY);
        return sa != sb ? sa > sb : a.leash < b.leash;
    };
    if (outside)
        std::sort(leashed.begin(), leashed.end(),
                  [](Candidate const& a, Candidate const& b) { return a.leash < b.leash; });
    else
        std::sort(leashed.begin(), leashed.end(), safer);
    std::sort(free.begin(), free.end(), safer);"""
assert s.count(old) == 1
s = s.replace(old, new)
open(p, "w").write(s)
