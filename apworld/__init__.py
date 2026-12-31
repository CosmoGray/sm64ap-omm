import typing
import os
import json
import logging
from .Items import item_data_table, action_item_data_table, cannon_item_data_table, item_table, SM64Item, \
    omm_move_item_data_table, omm_capture_item_data_table, OMM_CAPTURE_BITS, sm64ex_base_id
from Options import OptionError
from .Sparkly import (SPARKLY_MODES, LOCATIONS_PER_MODE, GRAND_STAR, enabled_sparkly_modes, sparkly_modes_bitmask,
                      sparkly_location_name, create_sparkly_locations, set_sparkly_rules)
from .Blocks import block_location_table, create_block_locations
from .Signs import sign_location_table, create_sign_locations, set_sign_rules
from .Captures import capture_location_table, create_capture_locations, set_capture_rules
from .Coins import select_coins, create_coin_locations, set_coin_rules, coin_capture_items
from .Fillers import BONUS_FILLERS, CHECK_RADAR_ITEM, pick_bonus_fillers
from .Traps import TRAPS, pick_traps, enabled_mask
from .Locations import location_table, SM64Location
from .Options import sm64_options_groups, SM64Options
from .Rules import set_rules
from .Regions import create_regions, sm64_level_to_entrances, SM64Levels
from BaseClasses import Item, Tutorial, ItemClassification, Region
from ..AutoWorld import World, WebWorld


class SM64Web(WebWorld):
    tutorials = [Tutorial(
        "Multiworld Setup Guide",
        "A guide to setting up SM64EX with Odyssey Mario's Moveset for MultiWorld.",
        "English",
        "setup_en.md",
        "setup/en",
        ["N00byKing"]
    )]

    option_groups = sm64_options_groups


class SM64World(World):
    """ 
    The first Super Mario game to feature 3D gameplay, it features freedom of movement within a large open world based on polygons,
    combined with traditional Mario gameplay, visual style, and characters.
    """

    game: str = "Super Mario 64 OMM"
    topology_present = False

    web = SM64Web()

    item_name_to_id = item_table
    location_name_to_id = location_table
    item_name_groups = {
        "Moves": set(action_item_data_table),
        "OMM Moves": set(omm_move_item_data_table),
        "Captures": set(omm_capture_item_data_table),
        "Traps": {name for name, _option in TRAPS},
        "Bonus Fillers": set(BONUS_FILLERS),
    }

    required_client_version = (0, 3, 5)

    area_connections: typing.Dict[int, int]

    options_dataclass = SM64Options

    number_of_stars: int
    move_rando_bitvec: int
    omm_move_vec: int
    omm_capture_vec: int
    filler_count: int
    star_costs: typing.Dict[str, int]

    # Spoiler specific variable(s)
    star_costs_spoiler_key_maxlen = len(max([
        'First Floor Big Star Door',
        'Basement Big Star Door',
        'Second Floor Big Star Door',
        'MIPS 1',
        'MIPS 2',
        'Endless Stairs',
    ], key=len))


    # OMM's Bowser is beaten by capturing a flaming Bob-omb, which starts with a Cappy throw: every Bowser fight needs
    # these two items, when the seed randomizes them. They are progression, whatever their usual classification.
    bowser_items: typing.List[str]

    def generate_early(self):
        self.bowser_items = []
        if self.options.enable_omm_move_rando and "Cappy Throw" in self.options.omm_move_rando_actions.value:
            self.bowser_items.append("Cappy Throw")
        if self.options.enable_capture_rando and "Bob-omb" in self.options.capture_rando_captures.value:
            self.bowser_items.append("Capture Bob-omb")
        if self.options.blocksanity:
            self.options.exclamation_boxes.value = 1  # the 1-Up blocks are blocks too
        max_stars = 120
        if (not self.options.enable_coin_stars):
            max_stars -= 15
        self.move_rando_bitvec = 0
        if self.options.enable_move_rando:
            double_jump_bitvec_offset = action_item_data_table['Double Jump'].code
            for action in self.options.move_rando_actions.value:
                max_stars -= 1
                self.move_rando_bitvec |= (1 << (action_item_data_table[action].code - double_jump_bitvec_offset))
        if self.options.exclamation_boxes:
            max_stars += 29
        # OMM moves and captures. Only the Bowser fights and the Sparkly Stars ask for them in logic. Each one takes an
        # item slot: those of the 1Up Mushrooms first (OMM has no lives), then of Power Stars if there aren't enough.
        goal = self.options.completion_type.value
        if goal == 2 and self.options.sparkly_stars.value < 1:
            raise OptionError(f"Super Mario 64 OMM ({self.player_name}): the Pink-Gold Bowser goal needs Sparkly Stars enabled.")
        if goal == 3 and self.options.sparkly_stars.value < 2:
            raise OptionError(f"Super Mario 64 OMM ({self.player_name}): the Crystal Bowser goal needs both Sparkly Stars modes enabled.")
        if goal == 4 and self.options.sparkly_stars.value < 2:
            raise OptionError(f"Super Mario 64 OMM ({self.player_name}): the All Bowsers goal needs both Sparkly Stars modes enabled.")
        self.omm_move_vec = 0
        self.omm_capture_vec = 0
        omm_item_count = 0
        if self.options.enable_omm_move_rando:
            for move in self.options.omm_move_rando_actions.value:
                self.omm_move_vec |= 1 << (omm_move_item_data_table[move].code - (sm64ex_base_id + 400))
                omm_item_count += 1
        if self.options.enable_capture_rando:
            for capture in self.options.capture_rando_captures.value:
                if capture == "Yoshi":
                    continue  # never randomized, only accepted so that older YAMLs still work
                self.omm_capture_vec |= 1 << OMM_CAPTURE_BITS[capture]
                omm_item_count += 1
        if self.options.check_radar == "item":
            omm_item_count += 1  # takes an item slot like them
        # Temporary fix: the logic doesn't know what each Sparkly Star challenge needs, so with Sparkly Stars every
        # randomized OMM move and capture is progression and required by all of them (see Sparkly.py)
        randomized = [
            name for name, data in omm_move_item_data_table.items()
            if self.omm_move_vec & (1 << (data.code - (sm64ex_base_id + 400)))
        ] + [
            name for name, data in omm_capture_item_data_table.items()
            if self.omm_capture_vec & (1 << (data.code - (sm64ex_base_id + 500)))
        ]
        self.sparkly_items = randomized if self.options.sparkly_stars.value else []
        # Capture-sanity checks ask for their own capture item and for Cappy Throw
        self.sanity_items = []
        if self.options.capture_sanity:
            self.sanity_items = [name for name in randomized if name == "Cappy Throw" or name.startswith("Capture ")]
            max_stars += len(capture_location_table)  # each new location holds one more item
        if self.options.blocksanity:
            max_stars += len(block_location_table)
        if self.options.sign_sanity:
            max_stars += len(sign_location_table)
        # Coinsanity: pick the coins now, each is one more item
        if self.options.coinsanity.value:
            self.options.permanent_coins.value = 1
        self.coin_outputs = select_coins(self)
        self.coin_items = coin_capture_items(self.coin_outputs, randomized)
        max_stars += len(self.coin_outputs)
        self.number_of_stars = min(self.options.amount_of_stars, max_stars - omm_item_count)
        if self.number_of_stars < 1:
            raise OptionError(f"Super Mario 64 OMM ({self.player_name}): too many OMM moves and captures are randomized "
                              f"({omm_item_count}) for the number of locations enabled.")
        if self.number_of_stars < self.options.amount_of_stars:
            logging.warning(f"Super Mario 64 OMM ({self.player_name}): reducing the total Power Stars from "
                            f"{self.options.amount_of_stars.value} to {self.number_of_stars} to make room for "
                            f"{omm_item_count} OMM move and capture items.")
        self.filler_count = max_stars - self.number_of_stars - omm_item_count
        self.star_costs = {
            'FirstBowserDoorCost': round(self.options.first_bowser_star_door_cost * self.number_of_stars / 100),
            'BasementDoorCost': round(self.options.basement_star_door_cost * self.number_of_stars / 100),
            'SecondFloorDoorCost': round(self.options.second_floor_star_door_cost * self.number_of_stars / 100),
            'MIPS1Cost': round(self.options.mips1_cost * self.number_of_stars / 100),
            'MIPS2Cost': round(self.options.mips2_cost * self.number_of_stars / 100),
            'StarsToFinish': round(self.options.stars_to_finish * self.number_of_stars / 100)
        }
        # Nudge MIPS 1 to match vanilla on default percentage
        if self.number_of_stars == 120 and self.options.mips1_cost == 12:
            self.star_costs['MIPS1Cost'] = 15
        self.topology_present = self.options.area_rando

    def create_regions(self):
        create_regions(self.multiworld, self.options, self.player)
        create_sparkly_locations(self.multiworld, self.options, self.player)
        create_capture_locations(self.multiworld, self.options, self.player)
        create_block_locations(self.multiworld, self.options, self.player)
        create_sign_locations(self.multiworld, self.options, self.player)
        create_coin_locations(self.multiworld, self.coin_outputs, self.player)

    def set_rules(self):
        self.area_connections = {}
        set_rules(self.multiworld, self.options, self.player, self.area_connections, self.star_costs, self.move_rando_bitvec)
        set_sign_rules(self.multiworld, self.options, self.player, self.move_rando_bitvec)
        set_sparkly_rules(self.multiworld, self.options, self.player, self.sparkly_items)
        set_capture_rules(self.multiworld, self.options, self.player, self.sanity_items, self.star_costs)
        set_coin_rules(self.multiworld, self.options, self.player, self.coin_outputs, self.coin_items)
        self.set_bowser_rules()
        if self.topology_present:
            # Write area_connections to spoiler log
            for entrance, destination in self.area_connections.items():
                self.multiworld.spoiler.set_entrance(
                    sm64_level_to_entrances[entrance] + " Entrance",
                    sm64_level_to_entrances[destination],
                    'entrance', self.player)

    def set_bowser_rules(self):
        """The five fights: the keys of Bowser 1 and 2, the Grand Stars of Bowser 4 and 5, and every goal (Bowser 3
        has no location of its own). This runs after the Sparkly rules, which replace the goal."""
        if not self.bowser_items:
            return
        from ..generic.Rules import add_rule

        def can_fight(state):
            return state.has_all(self.bowser_items, self.player)

        for key in ("Bowser in the Dark World Key", "Bowser in the Fire Sea Key"):
            add_rule(self.multiworld.get_location(key, self.player), can_fight)
        for mode in enabled_sparkly_modes(self.options):
            add_rule(self.multiworld.get_location(sparkly_location_name(mode, GRAND_STAR), self.player), can_fight)
        goal = self.multiworld.completion_condition[self.player]
        self.multiworld.completion_condition[self.player] = lambda state: goal(state) and can_fight(state)

    def create_item(self, name: str) -> Item:
        data = item_data_table[name]
        required = (name in self.bowser_items or name in self.sparkly_items or name in self.sanity_items
                    or name in self.coin_items)
        classification = ItemClassification.progression if required else data.classification
        item = SM64Item(name, classification, data.code, self.player)

        return item

    def create_items(self):
        # 1Up Mushrooms, some of them replaced by traps
        sparkly_modes = enabled_sparkly_modes(self.options)
        filler = self.filler_count + len(sparkly_modes) * (LOCATIONS_PER_MODE - 1)
        traps = pick_traps(self.options, self.random, filler)
        self.multiworld.itempool += [self.create_item(name) for name in traps]
        bonus = pick_bonus_fillers(self.options, self.random, filler - len(traps))
        self.multiworld.itempool += [self.create_item(name) for name in bonus]
        self.multiworld.itempool += [self.create_item("1Up Mushroom")
                                     for i in range(0, filler - len(traps) - len(bonus))]
        if self.options.check_radar == "item":
            self.multiworld.itempool.append(self.create_item(CHECK_RADAR_ITEM))
        # Power Stars
        star_range = self.number_of_stars
        # Vanilla 100 Coin stars have to removed from the pool if other max star increasing options are active.
        if self.options.enable_coin_stars == "vanilla":
            star_range -= 15
        self.multiworld.itempool += [self.create_item("Power Star") for i in range(0,star_range)]
        # Keys
        if (not self.options.progressive_keys):
            key1 = self.create_item("Basement Key")
            key2 = self.create_item("Second Floor Key")
            self.multiworld.itempool += [key1, key2]
        else:
            self.multiworld.itempool += [self.create_item("Progressive Key") for i in range(0,2)]
        # Caps
        self.multiworld.itempool += [self.create_item(cap_name) for cap_name in ["Wing Cap", "Metal Cap", "Vanish Cap"]]
        # Cannons
        if (self.options.buddy_checks):
            self.multiworld.itempool += [self.create_item(cannon_name) for cannon_name in cannon_item_data_table.keys()]
        # Moves
        double_jump_bitvec_offset = action_item_data_table['Double Jump'].code
        self.multiworld.itempool += [self.create_item(action)
                                     for action, itemdata in action_item_data_table.items()
                                     if self.move_rando_bitvec & (1 << itemdata.code - double_jump_bitvec_offset)]
        # Sparkly Stars: an unlock item per mode (the rest of their new locations are filler, counted above)
        self.multiworld.itempool += [self.create_item(SPARKLY_MODES[mode][1]) for mode in sparkly_modes]
        # OMM moves and captures
        self.multiworld.itempool += [self.create_item(move)
                                     for move, itemdata in omm_move_item_data_table.items()
                                     if self.omm_move_vec & (1 << (itemdata.code - (sm64ex_base_id + 400)))]
        self.multiworld.itempool += [self.create_item(capture)
                                     for capture, itemdata in omm_capture_item_data_table.items()
                                     if self.omm_capture_vec & (1 << (itemdata.code - (sm64ex_base_id + 500)))]

    def generate_basic(self):
        if not self.options.buddy_checks:
            self.multiworld.get_location("BoB: Bob-omb Buddy", self.player).place_locked_item(self.create_item("Cannon Unlock BoB"))
            self.multiworld.get_location("WF: Bob-omb Buddy", self.player).place_locked_item(self.create_item("Cannon Unlock WF"))
            self.multiworld.get_location("JRB: Bob-omb Buddy", self.player).place_locked_item(self.create_item("Cannon Unlock JRB"))
            self.multiworld.get_location("CCM: Bob-omb Buddy", self.player).place_locked_item(self.create_item("Cannon Unlock CCM"))
            self.multiworld.get_location("SSL: Bob-omb Buddy", self.player).place_locked_item(self.create_item("Cannon Unlock SSL"))
            self.multiworld.get_location("SL: Bob-omb Buddy", self.player).place_locked_item(self.create_item("Cannon Unlock SL"))
            self.multiworld.get_location("WDW: Bob-omb Buddy", self.player).place_locked_item(self.create_item("Cannon Unlock WDW"))
            self.multiworld.get_location("TTM: Bob-omb Buddy", self.player).place_locked_item(self.create_item("Cannon Unlock TTM"))
            self.multiworld.get_location("THI: Bob-omb Buddy", self.player).place_locked_item(self.create_item("Cannon Unlock THI"))
            self.multiworld.get_location("RR: Bob-omb Buddy", self.player).place_locked_item(self.create_item("Cannon Unlock RR"))

        if not self.options.exclamation_boxes:
            self.multiworld.get_location("CCM: 1Up Block Near Snowman", self.player).place_locked_item(self.create_item("1Up Mushroom"))
            self.multiworld.get_location("CCM: 1Up Block Ice Pillar", self.player).place_locked_item(self.create_item("1Up Mushroom"))
            self.multiworld.get_location("CCM: 1Up Block Secret Slide", self.player).place_locked_item(self.create_item("1Up Mushroom"))
            self.multiworld.get_location("BBH: 1Up Block Top of Mansion", self.player).place_locked_item(self.create_item("1Up Mushroom"))
            self.multiworld.get_location("HMC: 1Up Block above Pit", self.player).place_locked_item(self.create_item("1Up Mushroom"))
            self.multiworld.get_location("HMC: 1Up Block Past Rolling Rocks", self.player).place_locked_item(self.create_item("1Up Mushroom"))
            self.multiworld.get_location("SSL: 1Up Block Outside Pyramid", self.player).place_locked_item(self.create_item("1Up Mushroom"))
            self.multiworld.get_location("SSL: 1Up Block Pyramid Left Path", self.player).place_locked_item(self.create_item("1Up Mushroom"))
            self.multiworld.get_location("SSL: 1Up Block Pyramid Back", self.player).place_locked_item(self.create_item("1Up Mushroom"))
            self.multiworld.get_location("SL: 1Up Block Near Moneybags", self.player).place_locked_item(self.create_item("1Up Mushroom"))
            self.multiworld.get_location("SL: 1Up Block inside Igloo", self.player).place_locked_item(self.create_item("1Up Mushroom"))
            self.multiworld.get_location("WDW: 1Up Block in Downtown", self.player).place_locked_item(self.create_item("1Up Mushroom"))
            self.multiworld.get_location("TTM: 1Up Block on Red Mushroom", self.player).place_locked_item(self.create_item("1Up Mushroom"))
            self.multiworld.get_location("THI: 1Up Block THI Small near Start", self.player).place_locked_item(self.create_item("1Up Mushroom"))
            self.multiworld.get_location("THI: 1Up Block THI Large near Start", self.player).place_locked_item(self.create_item("1Up Mushroom"))
            self.multiworld.get_location("THI: 1Up Block Windy Area", self.player).place_locked_item(self.create_item("1Up Mushroom"))
            self.multiworld.get_location("TTC: 1Up Block Midway Up", self.player).place_locked_item(self.create_item("1Up Mushroom"))
            self.multiworld.get_location("TTC: 1Up Block at the Top", self.player).place_locked_item(self.create_item("1Up Mushroom"))
            self.multiworld.get_location("RR: 1Up Block Top of Red Coin Maze", self.player).place_locked_item(self.create_item("1Up Mushroom"))
            self.multiworld.get_location("RR: 1Up Block Under Fly Guy", self.player).place_locked_item(self.create_item("1Up Mushroom"))
            self.multiworld.get_location("RR: 1Up Block On House in the Sky", self.player).place_locked_item(self.create_item("1Up Mushroom"))
            self.multiworld.get_location("Bowser in the Dark World 1Up Block on Tower", self.player).place_locked_item(self.create_item("1Up Mushroom"))
            self.multiworld.get_location("Bowser in the Dark World 1Up Block near Goombas", self.player).place_locked_item(self.create_item("1Up Mushroom"))
            self.multiworld.get_location("Cavern of the Metal Cap 1Up Block", self.player).place_locked_item(self.create_item("1Up Mushroom"))
            self.multiworld.get_location("Vanish Cap Under the Moat 1Up Block", self.player).place_locked_item(self.create_item("1Up Mushroom"))
            self.multiworld.get_location("Bowser in the Fire Sea 1Up Block Swaying Stairs", self.player).place_locked_item(self.create_item("1Up Mushroom"))
            self.multiworld.get_location("Bowser in the Fire Sea 1Up Block Near Poles", self.player).place_locked_item(self.create_item("1Up Mushroom"))
            self.multiworld.get_location("Wing Mario Over the Rainbow 1Up Block", self.player).place_locked_item(self.create_item("1Up Mushroom"))
            self.multiworld.get_location("Bowser in the Sky 1Up Block", self.player).place_locked_item(self.create_item("1Up Mushroom"))

        if (self.options.enable_coin_stars == "vanilla"):
            self.multiworld.get_location("BoB: 100 Coins", self.player).place_locked_item(self.create_item("Power Star"))
            self.multiworld.get_location("WF: 100 Coins", self.player).place_locked_item(self.create_item("Power Star"))
            self.multiworld.get_location("JRB: 100 Coins", self.player).place_locked_item(self.create_item("Power Star"))
            self.multiworld.get_location("CCM: 100 Coins", self.player).place_locked_item(self.create_item("Power Star"))
            self.multiworld.get_location("BBH: 100 Coins", self.player).place_locked_item(self.create_item("Power Star"))
            self.multiworld.get_location("HMC: 100 Coins", self.player).place_locked_item(self.create_item("Power Star"))
            self.multiworld.get_location("LLL: 100 Coins", self.player).place_locked_item(self.create_item("Power Star"))
            self.multiworld.get_location("SSL: 100 Coins", self.player).place_locked_item(self.create_item("Power Star"))
            self.multiworld.get_location("DDD: 100 Coins", self.player).place_locked_item(self.create_item("Power Star"))
            self.multiworld.get_location("SL: 100 Coins", self.player).place_locked_item(self.create_item("Power Star"))
            self.multiworld.get_location("WDW: 100 Coins", self.player).place_locked_item(self.create_item("Power Star"))
            self.multiworld.get_location("TTM: 100 Coins", self.player).place_locked_item(self.create_item("Power Star"))
            self.multiworld.get_location("THI: 100 Coins", self.player).place_locked_item(self.create_item("Power Star"))
            self.multiworld.get_location("TTC: 100 Coins", self.player).place_locked_item(self.create_item("Power Star"))
            self.multiworld.get_location("RR: 100 Coins", self.player).place_locked_item(self.create_item("Power Star"))

    def get_filler_item_name(self) -> str:
        return "1Up Mushroom"

    def fill_slot_data(self):
        return {
            "AreaRando": self.area_connections,
            "MoveRandoVec": self.move_rando_bitvec,
            "OmmMoveRandoVec": self.omm_move_vec,
            "OmmCaptureRandoVec": self.omm_capture_vec,
            "OmmSparklyModes": sparkly_modes_bitmask(self.options),
            "OmmPinkGoldStarsRequired": self.options.pink_gold_stars_for_bowser.value,
            "OmmCrystalStarsRequired": self.options.crystal_stars_for_bowser.value,
            "OmmToadCaptureAllowed": 1,
            "OmmCaptureSanity": 1 if self.options.capture_sanity else 0,
            "OmmBlocksanity": 1 if self.options.blocksanity else 0,
            "OmmSignSanity": 1 if self.options.sign_sanity else 0,
            # What the "checks left" screen lists (128: sent at all; seeds without it show everything)
            "OmmShuffled": 128 | (1 if self.options.enable_coin_stars else 0)
                               | (2 if self.options.exclamation_boxes else 0),
            "OmmPermanentCoins": self.options.permanent_coins.value,
            "OmmCoinChecks": [output.location_id for output in self.coin_outputs],
            "OmmTrapsEnabled": enabled_mask(self.options),
            "OmmCheckRadar": self.options.check_radar.value,
            "OmmHueMode": self.options.hue_shift.value,
            "OmmHueSeed": self.random.randrange(1, 1 << 30),
            "DeathLink": self.options.death_link.value,
            "CompletionType": self.options.completion_type.value,
            **self.star_costs
        }

    def generate_output(self, output_directory: str):
        if self.multiworld.players != 1:
            return
        data = {
            "slot_data": self.fill_slot_data(),
            "location_to_item": {self.location_name_to_id[i.name] : item_table[i.item.name] for i in self.multiworld.get_locations()},
            "data_package": {
                "data": {
                    "games": {
                        self.game: {
                            "item_name_to_id": self.item_name_to_id,
                            "location_name_to_id": self.location_name_to_id
                        }
                    }
                }
            }
        }
        filename = f"{self.multiworld.get_out_file_name_base(self.player)}.apsm64omm"
        with open(os.path.join(output_directory, filename), 'w') as f:
            json.dump(data, f)

    def extend_hint_information(self, hint_data: typing.Dict[int, typing.Dict[int, str]]):
        if self.topology_present:
            er_hint_data = {}
            for entrance, destination in self.area_connections.items():
                regions = [self.multiworld.get_region(sm64_level_to_entrances[destination], self.player)]
                if regions[0].name == "Tiny-Huge Island (Huge)":
                    # Special rules for Tiny-Huge Island's dual entrances
                    reverse_area_connections = {destination: entrance for entrance, destination in self.area_connections.items()}
                    entrance_name = sm64_level_to_entrances[reverse_area_connections[SM64Levels.TINY_HUGE_ISLAND_HUGE]] \
                                    + ' or ' + sm64_level_to_entrances[reverse_area_connections[SM64Levels.TINY_HUGE_ISLAND_TINY]]
                    regions[0] = self.multiworld.get_region("Tiny-Huge Island", self.player)
                else:
                    entrance_name = sm64_level_to_entrances[entrance]
                regions += regions[0].subregions
                for region in regions:
                    for location in region.locations:
                        er_hint_data[location.address] = entrance_name
            hint_data[self.player] = er_hint_data

    def write_spoiler(self, spoiler_handle: typing.TextIO) -> None:
        # Write calculated star costs to spoiler.
        star_cost_spoiler_header = '\n\n' + self.player_name + ' Star Costs for Super Mario 64:\n\n'
        spoiler_handle.write(star_cost_spoiler_header)
        # - Reformat star costs dictionary in spoiler to be a bit more readable.
        star_costs_spoiler = {}
        star_costs_copy = self.star_costs.copy()
        star_costs_spoiler['First Floor Big Star Door'] = star_costs_copy['FirstBowserDoorCost']
        star_costs_spoiler['Basement Big Star Door'] = star_costs_copy['BasementDoorCost']
        star_costs_spoiler['Second Floor Big Star Door'] = star_costs_copy['SecondFloorDoorCost']
        star_costs_spoiler['MIPS 1'] = star_costs_copy['MIPS1Cost']
        star_costs_spoiler['MIPS 2'] = star_costs_copy['MIPS2Cost']
        star_costs_spoiler['Endless Stairs'] = star_costs_copy['StarsToFinish']
        for star, cost in star_costs_spoiler.items():
            spoiler_handle.write(f"{star:{self.star_costs_spoiler_key_maxlen}s} = {cost}\n")
