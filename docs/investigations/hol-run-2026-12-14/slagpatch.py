p = "src/Ai/Base/Actions/DungeonRunActions.cpp"
s = open(p).read()
old = """            if (!member->IsInCombat() || OnlyPassAttackers(*pass, member))
                continue;
        }"""
new = """            // What attacks the others on the way through is the tank's to take, as players' tank gathers the Slags and
            // leads them to the stairs (WoW-Pro, Halls of Lightning). Walking on past them, the tank left three Slags
            // on the fire mage for 40 s, out of combat itself and putting a stone on its weapon 11-50 yd off, until a
            // Blast Wave killed her (hol-run-2026-12-14 b13 realm 1; 52-129 Slag hits a batch on members 15 yd or
            // more from the tank, b8-b13). Reported as fighting, the member is walked to and its attackers taken;
            // the walk on resumes once nothing attacks anyone but the tank.
            if (member != bot && PlayerbotAI::IsTank(bot) && member->IsInCombat() && !member->getAttackers().empty())
            {
                reason = Acore::StringFormat("{} in combat in the pass", member->GetName());
                fighting = member;
                return false;
            }
            if (!member->IsInCombat() || OnlyPassAttackers(*pass, member))
                continue;
        }"""
assert s.count(old) == 1
s = s.replace(old, new)
open(p, "w").write(s)
