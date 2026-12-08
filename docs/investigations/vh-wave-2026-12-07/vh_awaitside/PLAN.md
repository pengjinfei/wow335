# vh_awaitside — off-portal point when the tank stands on the portal

Base: playerbots `514440e3` (vh_pullend2 + vh_pullend2b, 16/16, 7 deaths, 3 spawn-kills in 2b).

Evidence: vh_pullend2b realm 3, 66 s. The tank stood on the south ledge portal (1890.6, 753.5, 48.7). "await off portal"
picked the 16 yd ring point nearest the tank; with the tank on the portal every point ties and the first (due east,
1906.6, 753.5) won. The mage walked up the stairs and across the portal to it, the wave (2 × 32191) stepped out
next to her and killed her in 2 s; she died at (1905.3, 753.4).

Change (one variable, `MoveFromPortalAction::MoveOff`): when the tank is within 12 yd of the portal, the point nearest
oneself, and the ring may go 10 yd below the portal (stairs/ramp) instead of 3. Otherwise unchanged.

Binary `ws-vh-awaitside` 9c13b8f9…; route unchanged (fff754f9…). 8 runs.

Metrics: kills, deaths, spawn-kills (vh_metrics), deaths by member; non-tank on the portal ledge within 12 yd of an open
portal at wave spawn.

Risk: a point below the ledge may lack sight of the portal edge for ranged (LOS is still checked from 2 yd up).
