# vh_ghost: await skips hidden portals

Basis: vh_portal2 realm 5 (7/8 batch) wiped on the south-east ledge. An elite portal at location 4 (1890.6,753.5)
released its elites at ~730 s; a keeper portal opened at location 3 (1927.6,758.4) before they died at 747-751 s, so
their death reports went to the newer portal (violet_hold.cpp: mobs report to Instance DATA_TELEPORTATION_PORTAL) and
the old one, hidden by SetVisible(false), never died. The leader waited by it ("awaited at ... (1890.6,753.5)") while
the keeper sent trash every 20 s; approach to the keeper from that ledge was los=false moved=false; healer died 813 s.

Change: await skips creatures that are not visible (Unit::IsVisible). Binary ws-vh-ghost
59b6c30e...; route unchanged (1246ffbf...).

Measure: kills/8, breaches, "awaited at" traces pointing at a portal with no keeper/elites, keeper first-sample to combat.
Risk: none expected for keeper portals (they stay visible); the only change is for hidden elite portals.
