W=$(wslpath 'C:\Users\pengjinfei')
cd ~/IdeaProjects/github/wow335
ss -ltn | grep -cE ':4500[0-5] '; pgrep -fa run_m | head -2
git fetch -q $W/mgmt-heroic11.bundle heroic-regress-2026-12-16:heroic-sync-tmp && git merge -q --ff-only heroic-sync-tmp && git branch -D heroic-sync-tmp -q; git log --oneline -1 | cut -c1-60
cd azerothcore-wotlk
git -C modules/mod-playerbots fetch -q $W/pb-heroic8.bundle heroic-regress-2026-12-16:heroic-sync-tmp && git -C modules/mod-playerbots merge -q --ff-only heroic-sync-tmp && git -C modules/mod-playerbots branch -D heroic-sync-tmp -q
git -C modules/mod-playerbots log --oneline -1 | cut -c1-60
(setsid nohup bash -lc "nice -n 10 cmake --build var/build/obj --target worldserver -j8 > ~/build-heroic-m8.log 2>&1; echo exit=\$? >> ~/build-heroic-m8.log" > /dev/null 2>&1 &)
sleep 20; tail -1 ~/build-heroic-m8.log | cut -c1-100; echo wsl-build-started
