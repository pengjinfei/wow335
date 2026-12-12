p = "/Users/pengjinfei/IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots/src/Ai/Dungeon/FoS/FoSActions.cpp"
s = open(p).read()
old = """        // From in front, the straight line to behind him runs along the beam: go round the side first.
        float const rel = Position::NormalizeOrientation(boss->GetAngle(bot) - facing);
        float const side = rel > M_PI ? rel - 2 * M_PI : rel;
        float const behind = std::fabs(side) < M_PI / 2
            ? Position::NormalizeOrientation(facing + std::copysign(2 * M_PI / 3, side))
            : Position::NormalizeOrientation(facing + M_PI);
        float const x = boss->GetPositionX() + 6.0f * std::cos(behind);
        float const y = boss->GetPositionY() + 6.0f * std::sin(behind);"""
new = """        // From in front, go round him at the same distance, 60 degrees a step: a straight line to a point beside or
        // behind him runs along the beam, and the picked player, 15-24 yd out at the beam's start, walked it in to
        // 6 yd and died in 4 of 5 sweeps (2026-12-13 fos_stack).
        float const rel = Position::NormalizeOrientation(boss->GetAngle(bot) - facing);
        float const side = rel > M_PI ? rel - 2 * M_PI : rel;
        bool const inFront = std::fabs(side) < M_PI / 2;
        float const radius = inFront ? std::max(bot->GetExactDist2d(boss), 7.0f) : 6.0f;
        float const behind = inFront
            ? Position::NormalizeOrientation(facing + side + std::copysign(M_PI / 3, side))
            : Position::NormalizeOrientation(facing + M_PI);
        float const x = boss->GetPositionX() + radius * std::cos(behind);
        float const y = boss->GetPositionY() + radius * std::sin(behind);"""
assert s.count(old) == 1
open(p, "w").write(s.replace(old, new)); print("ok")
