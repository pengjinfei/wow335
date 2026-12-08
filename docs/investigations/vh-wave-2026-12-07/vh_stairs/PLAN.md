# vh_stairs — off-portal points on the stairs whatever the tank does

Base: vh_awaitside (7/8, 8 deaths; FINDINGS there). Its change only applied with the tank within 12 yd of the portal;
in realm 7 the tank was on the stairs 17 yd off and the mage still stood at the due-east point of the south ledge
portal (1906.64, 753.47), killed when the tank stepped onto the portal.

Change (one variable over vh_awaitside, `MoveFromPortalAction::MoveOff`): ring points may be up to 10 yd below the
portal always (was 3 unless the tank was on the portal). Side rule unchanged (tank, or oneself with the tank on it).
This also applies to the in-combat standoff of healers and ranged.

Binary `ws-vh-stairs` 4db096b9…; route unchanged. 8 runs, must end before 12:00.

Metrics: kills, deaths, deaths to invaders ≤7 s old (3 in each of the last two batches), non-tanks at a ledge ring point.
