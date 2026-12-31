# Odyssey Mario's Moveset Archipelago
A fork of SM64EX-OMM that works with Archipelago Multiworlds

The game will literally not let you play unless you're connected to an Archipelago Multiworld Randomizer. If you want to play Odyssey Mario's Moveset on its own, please download the game from [PeachyPeach's Odyssey Mario Moveset SM64EX repo](https://github.com/PeachyPeachSM64/sm64ex-omm).

# About & Credits
AP Implementation based on [N00byKing's SM64EX](https://github.com/N00byKing/sm64ex) as well as [the launcher](https://github.com/N00byKing/SM64AP-Launcher), this patch lets you connect to Archipelago in-game rather than going through a launcher.

Full credits for Odyssey Mario's Moveset can be found in [its repo](https://github.com/PeachyPeachSM64/sm64ex-omm), special thanks to PeachyPeach for her permission to make this.

# New YAML Options
These are the yaml options that are new to sm64ap-omm, there are more not listed that are derived from N00byKing's sm64ex AP. All descriptions are what happens when true unless specified.

*OMM moves and captures are only required by logic for the Bowser fights (Cappy Throw and Capture Bob-omb), Sparkly Stars, and capture-sanity.*

**Heavily recommended: do not enable Sparkly Stars together with any movement or capture randomization.**

## Moves and captures

enable-omm-move-rando - Randomizes the following moves into logic:
- Cappy Throw
- Cappy Bounce
- Cappy Vault
- Midair Spin
- Roll
- Spin Jump
- Water Dash

omm_move_rando_actions - A list of which of those moves get randomized. All of them by default.

enable_capture_rando - Randomizes all captures into logic.

capture_rando_captures - A list of which captures get randomized. All of them by default.

capture_sanity - The first time you capture each enemy type is a check. 40 extra checks.

## Extra checks

blocksanity - Every breakable ! block is a check. Also turns on exclamation_boxes.

permanent_coins - Coins stay collected between visits and deaths, so the 100 coin star can be earned over several visits.

coinsanity - 0 to 100. That percentage of individual coins are checks, and they sparkle. About 2100 checks at 100. Also turns on permanent_coins.

coin_check_types - Which coins coinsanity can pick: Yellow Coins, Red Coins, Blue Coins, Enemy Coins.

sign_sanity - The first time you read each sign is a check. 91 extra checks.

## Sparkly Stars

sparkly_stars - Options: 'off', 'pink_gold', 'pink_gold_and_crystal'. Enables post-game challenge stars, 30 extra checks per mode. 60 total if pink_gold_and_crystal is enabled. Each mode is unlocked by its own item, and Crystal does not require Pink-Gold.

pink_gold_stars_for_bowser - Normally 29, you can set this to not require collecting every Pink-Gold Star before the Pink-Gold Bowser Fight. Minimum is 1.

crystal_stars_for_bowser - Normally 29, you can set this to not require collecting every Crystal Star before the Crystal Bowser Fight. Minimum is 1.

completion_type - New goals: 'pink_gold_bowser', 'crystal_bowser', and 'all_bowsers' (all five). The last two need both Sparkly Stars modes.

## Visuals

hue_shift - Options: 'off', 'per_level', 'random_each_entry'. Changes the colors of each level.

## Filler items and check radar

health_refill_percentage - 0 to 100, default 25. The percentage of filler 1-Ups replaced by a Health Refill, which fills you up to your current maximum. The 1-Ups you still receive take you up to 6 health.

check_radar - Options: 'off', 'always', 'item'. Default 'always'. Points you toward the checks left in a level once you've collected all of its stars. With 'item', you have to receive the radar first. Choose how it looks in Options, Odyssey Mario's Moveset, Extras.

## Traps

**Photosensitivity warning: the Rainbow trap changes colors constantly. Remove it from enabled_traps if you have epilepsy or sensitive eyes.**

trap_percentage - 0 to 100, default 5. The percentage of 1-Ups replaced by traps. A seed with no extra checks has no spare 1-Ups, so it gets no traps.

enabled_traps - A list of which traps can happen:

- Black and White (30 seconds)
- Darkness (30 seconds)
- Upside-Down, controls included (30 seconds)
- Horizontal Flip, controls included (30 seconds)
- Rainbow (30 seconds)
- 1-Health
- Lose Cappy (15 seconds)
- Runaway Coins (15 seconds)

Each trap also has its own weight option (for example darkness_trap_weight), 0 to 100, default 50, which sets how often it comes up.

# How to play
This can be found in the Readme of the release as well.

1. Download the latest [SM64AP-OMM.zip.](https://github.com/CosmoGray/sm64ap-omm/releases)
2. You can find the apworld and a test YAML in the "Archipelago" folder in the same directory as this readme. Make sure your host has installed the apworld before generating.
3. Place a legally obtained US ROM of Super Mario 64 in the same directory as "sm64.smex.exe" (In the "Game" folder)
4. Open the game
5. Once your Archipelago is being hosted, use your controller to select the "Archipelago" option at the bottom of the main menu
6. Select the fields and use your keyboard to input the correct information to connect, then press "Connect"
7. You can select a file in the "Play" menu, but I prefer pressing the Start button to skip the intro cutscene on "Play without saving." The apworld will load what you've already gotten.
