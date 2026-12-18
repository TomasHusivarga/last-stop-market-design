# Last Stop Market — The game idea

> **Current design · D-055** — Build a ferry business on a river between lives. Buy a second dock while the first one keeps earning. [Real-time rules and test cases](../REALTIME_RIVER.md). Earlier shift, unlock and settlement rules below are historical.

## Previous design reference

## The short version

The idea is to run ferry stops in a quiet afterlife harbor. Spirits show up in groups, use the services they need, and try to catch the right boat. You place the ticket desk, queues, and supplies, start a shift, and see how your setup works. Later, you connect five stops and save plans for the ones you aren't running yourself.

You don't steer the ferries; they follow their schedule. Your job is to get each stop ready so people can catch them.

## What a shift looks like

Before a shift, set up the stop and keep a clear step-free path open. During the shift, groups of spirits arrive, use the services they need, and head for a ferry. You can step in when queues and boat times start to clash. When it ends, check who got on, what sold, and where people had to wait.

Every network shift lasts three minutes, with ferries leaving halfway through and again at the end. After the first six Tinbell missions, you can pick one stop to manage while the others use the layouts, supplies, and plans you saved. You can pick a different stop next time.

You earn fares when people catch the ferry and money when they finish a service. Spend it on supplies, research, upgrades, and more room. Nothing earns money while you're away or between shifts.

## How the game gets bigger

The story has **30 missions** across five chapters. Along the way, you open up new services, learn how to handle weather, and get tools for running more than one station. Each station starts on a 12-by-8 grid. You can buy two expansions to grow it to 14-by-8 and then 16-by-8.

Good service can improve a station's reputation and bring in more passengers. That gives you more business, but also more people to handle. We still need to check that this never leaves you stuck with a station you cannot fix.

The plan also has **12 extra challenges** and **three open-play setups**. Later, the Coastal Service Charter asks you to keep all five stops running for five shifts. You manage a different stop each time while your saved plans handle the other four. Layouts and upgrades carry over, and you finish all five shifts before starting another try.

## The look we picked

The setting is called **Spectral River Harbor**. It is a peaceful afterlife crossing, with spirit passengers, dark stone docks, teal spectral light, and warm lanterns. The mood should feel mysterious and welcoming, not scary.

You approved these three pictures as the guide for the look. One shows the harbor, one shows a station with spirits and a ferry, and one shows the network at its biggest. They are concept art, not screenshots or finished game assets.

![Concept art of a lantern-lit dock with spirits and a ferry](outputs/concept-art-preview/spectral-river-harbor-terminal-concept-02.png)

![Wide concept-art view of the Spectral River Harbor](outputs/concept-art-preview/spectral-river-harbor-key-art-01.png)

![Concept art of five connected harbor stops](outputs/concept-art-preview/spectral-river-harbor-charter-finale-03.png)

The look changes how the game feels, not how the rules work. Station sizes, ferry times, and results come from the written design.

## What we have—and what we do not

The game rules and visual direction are written down. We have models that help check the numbers, but no playable game yet and no player tests. So we do not know yet whether the shifts are fun, balanced, or easy to understand. We have not picked a platform or price either.

## The first thing to build

I'd start with one short Tinbell mission: one stop, three groups of passengers, a ticket desk, and one ferry leaving after 90 seconds. We'd add start and pause controls and a report that shows what happened.

That would tell us whether the basic loop makes sense: set up the stop, run a shift, and understand the result. It wouldn't prove the full five-stop game is fun or ready to build.

Would you want to build this small version first? Is there a rule you would change before we start? The [full game rules](../15_Decision_Records/INCREMENTAL_REDESIGN_CONTRACT.md) and [first-build plan](FIRST_VERTICAL_SLICE.md) have the details.
