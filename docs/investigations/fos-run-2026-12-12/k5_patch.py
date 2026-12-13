p = "/Users/pengjinfei/IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots/src/Ai/Dungeon/FoS/FoSActions.cpp"
s = open(p).read()
old = """        if (inFront && std::fabs(lateral) < halfWidth + 0.5f)
        {"""
new = """        // Which way the beam turns is a coin toss (spell_wailing_souls_periodic_aura::Load). The picked player starts
        // on its line, so any side he picks is a guess, and running the way it turns lets it follow him at his
        // distance times 6 degrees a second: 4-5 ticks and three deaths in fos_final b1, against 1-2 when he guessed
        // right. The first tick turns it 3 degrees before it hits, so wait for that and run the other way (the side
        // he is then on); he cannot leave the band before the first tick anyway.
        if (inFront && !casting && std::fabs(side) < 1.5f * M_PI / 180.0f)
            return true;

        if (inFront && std::fabs(lateral) < halfWidth + 0.5f)
        {"""
assert s.count(old) == 1
open(p, "w").write(s.replace(old, new)); print("ok")
