## A. by category (chains whose first engage is on a non-tank member)

| category | base 64 | fix 88 | fix3 16 | merged 32 | all 200 | creatures | victim damage 10 s | below 40% | died | same situation, first victim the tank | non-tank share | tank reacts: median / p90 s | none in 60 s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| edge:cc | 15 | 18 | 5 | 13 | 51 | 157 | 248296 | 4 | 1 | 10 | 83% | 3.0 / 6.2 | 0 |
| edge:nocc | 23 | 25 | 8 | 21 | 77 | 168 | 289663 | 3 | 0 | 439 | 14% | 2.5 / 4.7 | 2 |
| patrol:held | 44 | 55 | 14 | 33 | 146 | 416 | 671923 | 8 | 1 | 118 | 55% | 2.2 / 3.5 | 1 |
| patrol:march | 26 | 33 | 15 | 10 | 84 | 225 | 334867 | 5 | 0 | 681 | 10% | 1.9 / 4.0 | 0 |
| stop | 10 | 11 | 3 | 7 | 31 | 83 | 185099 | 3 | 0 | 24 | 56% | 2.5 / 3.9 | 0 |
| march | 6 | 5 | 4 | 8 | 23 | 51 | 101357 | 1 | 0 | 471 | 4% | 2.8 / 5.8 | 0 |
| cc:cast | 34 | 44 | 22 | 35 | 135 | 472 | 376286 | 4 | 0 | 0 | 100% | 4.7 / 12.2 | 1 |
| cc:sneak | 0 | 1 | 0 | 2 | 3 | 15 | 30943 | 1 | 1 | 0 | 100% | 2.7 / 3.6 | 0 |
| hit-first | 2 | 2 | 0 | 3 | 7 | 10 | 29645 | 0 | 0 | 98 | 6% | 7.2 / 11.2 | 0 |
| other | 1 | 6 | 0 | 1 | 8 | 16 | 25619 | 0 | 0 | 2 | 80% | 2.6 / 6.0 | 2 |
| pull:seen | 36 | 45 | 13 | 21 | 115 | 213 | 444901 | 2 | 0 | 254 | 31% | 2.9 / 5.8 | 1 |
| pull:hit | 0 | 2 | 3 | 1 | 6 | 15 | 20427 | 0 | 0 | 1402 | 0% | 2.0 / 7.5 | 0 |
| fight:walker | 39 | 53 | 9 | 15 | 116 | 249 | 271550 | 1 | 0 | 164 | 41% | 1.2 / 2.5 | 0 |
| fight:new | 16 | 18 | 4 | 7 | 45 | 75 | 164298 | 4 | 0 | 105 | 30% | 1.4 / 5.0 | 2 |
| fight:same | 6 | 13 | 7 | 2 | 28 | 33 | 57869 | 1 | 1 | 66 | 29% | 1.1 / 2.1 | 2 |
| fight:hit | 6 | 5 | 3 | 2 | 16 | 44 | 29549 | 1 | 0 | 6 | 72% | 1.9 / 9.6 | 0 |
| offroute | 257 | 324 | 50 | 159 | 790 | 1483 | 1035202 | 2 | 0 | 866 | 47% | 1.3 / 4.2 | 152 |
| script | 546 | 743 | 144 | 217 | 1650 | 6914 | 3114623 | 12 | 1 | 1298 | 55% | 1.3 / 7.2 | 107 |

pre-fight, on-route (first ten rows): 565 chains, base 161 (2.52/run), fix 200 (2.27/run), fix3 71 (4.44/run), merged 133 (4.16/run); damage 2293698, below 40% 29, died 3

## B. pre-fight on-route chains per run, by dungeon and build (count / runs)

| dungeon | base | fix | fix3 | merged | all | per run | main categories |
|---|---|---|---|---|---:|---:|---|
| nexus | 26 / 4 | 34 / 5 | 17 / 2 | 62 / 9 | 139 | 7.0 | patrol:held=50 edge:cc=26 cc:cast=22 patrol:march=17 |
| uk | 24 / 4 | 26 / 5 | 10 / 2 | 3 / 1 | 63 | 5.2 | cc:cast=15 edge:cc=13 patrol:march=10 patrol:held=9 |
| hos | 22 / 4 | 23 / 5 | 14 / 2 | 2 / 1 | 61 | 5.1 | patrol:held=36 patrol:march=13 edge:nocc=6 stop=3 |
| pos | 10 / 4 | 22 / 6 | 13 / 3 | 45 / 9 | 90 | 4.1 | cc:cast=47 edge:nocc=14 edge:cc=7 patrol:held=6 |
| hol | 18 / 4 | 18 / 5 | - | 3 / 1 | 39 | 3.9 | patrol:held=13 edge:nocc=10 march=5 patrol:march=5 |
| dtk | 12 / 4 | 16 / 5 | 8 / 2 | 7 / 1 | 43 | 3.6 | cc:cast=23 patrol:march=7 patrol:held=5 hit-first=3 |
| ak | 15 / 4 | 17 / 7 | - | 6 / 1 | 38 | 3.2 | patrol:march=22 patrol:held=8 cc:cast=3 march=2 |
| gd | 14 / 4 | 20 / 6 | 6 / 2 | 1 / 1 | 41 | 3.2 | cc:cast=22 patrol:held=6 edge:cc=3 other=3 |
| up | 13 / 4 | 11 / 5 | - | 3 / 1 | 27 | 2.7 | edge:nocc=16 patrol:held=8 patrol:march=2 stop=1 |
| fos | 5 / 4 | 12 / 6 | 3 / 1 | 1 / 1 | 21 | 1.8 | patrol:held=5 stop=5 patrol:march=5 cc:cast=3 |
| an | 2 / 4 | 1 / 5 | - | 0 / 1 | 3 | 0.3 | edge:nocc=3 |
| cos | 0 / 4 | 0 / 5 | - | 0 / 1 | 0 | 0.0 |  |
| vh | 0 / 4 | 0 / 5 | - | 0 / 1 | 0 | 0.0 |  |
| oc | 0 / 4 | 0 / 5 | - | 0 / 1 | 0 | 0.0 |  |
| toc5 | 0 / 4 | 0 / 6 | - | 0 / 1 | 0 | 0.0 |  |
| hor | 0 / 4 | 0 / 7 | 0 / 2 | 0 / 1 | 0 | 0.0 |  |

## C. top positions (dungeon, route item), pre-fight on-route

| # | dungeon | item | what | runs | chains on non-tank (base/fix/fix3/merged) | runs hit | first on tank | categories | damage 10 s | below 40% | died | route flags |
|---:|---|---|---|---:|---|---:|---:|---|---:|---:|---:|---|
| 1 | pos | pack 152 | 2xHungering Ghoul, 1xDeathwhisper Shadowcaster,  | 22 | 22 (4/6/3/9) | 22 | 0 | cc:cast=11 edge:nocc=5 edge:cc=5 patrol:held=1 | 64438 | 3 | 0 | side=0 |
| 2 | nexus | pack 598 | 1xMage Hunter Ascendant, 1xMage Hunter Initiate, | 20 | 20 (4/5/2/9) | 20 | 0 | edge:cc=16 edge:nocc=2 cc:cast=2 | 121522 | 2 | 1 | side=0 |
| 3 | nexus | pack 783 | 1xMage Hunter Ascendant, 1xMage Hunter Initiate, | 20 | 19 (3/5/2/9) | 18 | 0 | edge:cc=8 stop=3 cc:cast=3 patrol:held=2 march=2 edge:nocc=1 | 126290 | 3 | 0 | side=0 |
| 4 | pos | pack 148 | 6xSkeletal Slave, 1xDeathwhisper Necrolyte | 22 | 17 (2/5/2/8) | 17 | 3 | cc:cast=12 stop=2 cc:sneak=1 march=1 edge:cc=1 | 24038 | 0 | 0 | side=0 |
| 5 | nexus | pack 751 | 1xMage Hunter Ascendant, 2xMage Hunter Initiate, | 20 | 16 (4/4/2/6) | 16 | 5 | cc:cast=12 stop=3 cc:sneak=1 | 90369 | 1 | 0 | hold,side=0,pull=35 |
| 6 | nexus | pack 1636 | 1xCrystalline Tender, 2xCrystalline Keeper | 20 | 13 (2/4/1/6) | 13 | 1 | patrol:held=12 patrol:march=1 | 100743 | 2 | 0 | side=1 |
| 7 | hos | pack 40 | 2xDark Rune Warrior, 1xDark Rune Theurgist | 12 | 12 (4/5/2/1) | 12 | 0 | patrol:held=12 | 66038 | 2 | 0 | from,side=0,pull=36,clear |
| 8 | pos | pack 801 | 1xGeist Ambusher | 22 | 12 (1/3/1/7) | 12 | 0 | cc:cast=8 edge:nocc=3 edge:cc=1 | 41570 | 0 | 0 | side=0 |
| 9 | nexus | pack 1503 | 1xCrazed Mana-Surge, 4xCrazed Mana-Wraith | 20 | 12 (3/3/1/5) | 10 | 11 | patrol:held=9 edge:nocc=2 patrol:march=1 | 39419 | 0 | 0 | side=0 |
| 10 | hos | pack 146 | 1xDark Rune Warrior, 1xDark Rune Elementalist, 1 | 12 | 10 (5/4/1/0) | 8 | 12 | patrol:held=8 hit-first=1 patrol:march=1 | 56598 | 0 | 0 | side=0 |
| 11 | uk | pack 178 | 1xDragonflayer Weaponsmith | 12 | 10 (4/4/2/0) | 7 | 3 | patrol:march=6 march=3 patrol:held=1 | 19907 | 0 | 0 | side=1 |
| 12 | nexus | pack 2276 | 2xCrystalline Tender, 2xCrystalline Keeper | 20 | 9 (1/2/2/4) | 9 | 4 | cc:cast=4 patrol:held=3 patrol:march=1 cc:sneak=1 | 76938 | 2 | 1 | side=0 |
| 13 | gd | pack 1030 | 3xRuins Dweller | 13 | 8 (3/4/1/0) | 8 | 5 | cc:cast=8 | 64052 | 2 | 0 | side=0 |
| 14 | uk | pack 1383 | 1xDragonflayer Bonecrusher, 1xDragonflayer Heart | 12 | 8 (2/4/2/0) | 8 | 4 | edge:cc=5 edge:nocc=3 | 27979 | 0 | 0 | side=0 |
| 15 | dtk | pack 1077 | 1xRisen Drakkari Death Knight | 12 | 8 (2/4/1/1) | 8 | 0 | cc:cast=8 | 21308 | 0 | 0 | hold,from,side=0,pull=35 |
| 16 | pos | pack 194 | 6xSkeletal Slave, 1xDeathwhisper Necrolyte | 22 | 8 (1/1/2/4) | 8 | 3 | cc:cast=8 | 595 | 0 | 0 | hold,from,side=0,pull=24 |
| 17 | dtk | pack 226 | 2xScourge Reanimator, 2xRisen Drakkari Warrior,  | 12 | 7 (2/3/2/0) | 4 | 8 | cc:cast=4 hit-first=2 patrol:march=1 | 18341 | 0 | 0 | side=0 |
| 18 | uk | pack 673 | 2xTunneling Ghoul | 12 | 7 (3/3/1/0) | 7 | 5 | edge:cc=3 edge:nocc=2 patrol:held=1 cc:cast=1 | 1663 | 0 | 0 | side=0 |
| 19 | nexus | pack 515 | 1xMage Hunter Ascendant, 2xMage Slayer | 20 | 6 (1/4/0/1) | 6 | 11 | patrol:held=4 patrol:march=2 | 42616 | 1 | 0 | side=0 |
| 20 | pos | pack 804 | 1xGeist Ambusher | 22 | 6 (1/1/0/4) | 6 | 1 | cc:cast=3 hit-first=3 | 42099 | 0 | 0 | side=0 |
| 21 | up | pack 1160 | 2xYmirjar Berserker | 10 | 6 (2/3/0/1) | 6 | 3 | patrol:held=6 | 40367 | 1 | 1 | hold,from,side=0,pull=25 |
| 22 | pos | pack 1533 | 2xWrathbone Sorcerer, 2xWrathbone Skeleton | 22 | 6 (0/2/1/3) | 6 | 11 | march=2 cc:cast=2 other=1 stop=1 | 37125 | 1 | 0 | side=0 |
| 23 | hol | pack 203 | 1xHardened Steel Berserker, 2xHardened Steel Sky | 10 | 6 (3/3/0/0) | 5 | 5 | edge:nocc=2 patrol:held=2 patrol:march=1 march=1 | 22649 | 0 | 0 | side=0 |
| 24 | dtk | pack 1075 | 2xRisen Drakkari Warrior, 1xDrakkari Guardian | 12 | 6 (2/2/1/1) | 6 | 0 | cc:cast=6 | 21308 | 0 | 0 | hold,from,side=0,pull=40 |
| 25 | uk | pack 1617 | 1xDragonflayer Bonecrusher, 1xDragonflayer Heart | 12 | 6 (2/3/1/0) | 6 | 7 | edge:cc=5 cc:cast=1 | 17928 | 0 | 0 | side=0 |

## D. tank reaction (engage -> first tank spell or hit on a creature of the chain, or Righteous Defense on the victim)

| category | n | <= 1.5 s | 1.5-3 | 3-5 | 5-10 | > 10 | none in 60 s |
|---|---:|---:|---:|---:|---:|---:|---:|
| edge:cc | 51 | 1 | 23 | 19 | 8 | 0 | 0 |
| edge:nocc | 77 | 8 | 40 | 25 | 2 | 0 | 2 |
| patrol:held | 146 | 24 | 89 | 27 | 4 | 1 | 1 |
| patrol:march | 84 | 33 | 33 | 15 | 3 | 0 | 0 |
| stop | 31 | 2 | 15 | 11 | 2 | 1 | 0 |
| march | 23 | 2 | 10 | 7 | 4 | 0 | 0 |
| cc:cast | 135 | 6 | 26 | 43 | 37 | 22 | 1 |
| cc:sneak | 3 | 0 | 2 | 1 | 0 | 0 | 0 |
| hit-first | 7 | 1 | 1 | 0 | 4 | 1 | 0 |
| other | 8 | 3 | 1 | 1 | 1 | 0 | 2 |
| pull:seen | 115 | 19 | 40 | 38 | 16 | 1 | 1 |
| fight:walker | 116 | 81 | 29 | 6 | 0 | 0 | 0 |
| fight:new | 45 | 23 | 9 | 6 | 4 | 1 | 2 |

## E. who

| category | priest | mage | shaman | rogue |
|---|---:|---:|---:|---:|
| edge:cc | 7 | 16 | 21 | 7 |
| edge:nocc | 12 | 15 | 31 | 19 |
| patrol:held | 21 | 44 | 51 | 30 |
| patrol:march | 13 | 18 | 25 | 28 |
| stop | 2 | 5 | 10 | 14 |
| march | 5 | 5 | 4 | 9 |
| cc:cast | 68 | 54 | 6 | 7 |
| cc:sneak | 0 | 0 | 0 | 3 |
| hit-first | 5 | 0 | 2 | 0 |
| other | 0 | 0 | 3 | 5 |

## F. off-route and script, top entries

offroute: nexus 26793 x208, hol 28585 x125, cos 27737 x124, hor 38177 x84, hor 38172 x28, pos 14881 x22, fos 36551 x18, gd 29630 x16, hor 37068 x14, up 26685 x10, up 26683 x10, up 26684 x10
script: hos 27983 x108, nexus 26746 x104, hos 27984 x72, ak 30178 x51, gd 29713 x48, dtk 27598 x42, hor 37069 x42, hos 28384 x41, ak 30625 x39, nexus 26918 x38, uk 32246 x38, an 29209 x36
