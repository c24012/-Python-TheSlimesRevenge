from common import enter,load_json,choice
from .treasure_hunt_ui import TreasureHuntUI
from datastores.treasures_datastore import TreasuresDataStore as TStore

class TreasureHunt:
    def __init__(self,player,floor):
        self.player = player
        self.floor = floor
        self.ui = TreasureHuntUI(player,floor)
        self.start()
        
    def start(self):
        #導入UI
        enter(self.ui.start_treasure_hunt)
        self.select_treasure()

    #お宝の抽選
    def select_treasure(self):
        treasures_data = load_json(f"floors/floor_{self.floor}.json")["treasures"]
        treasures_weights = []
        #レア度で重み付け
        for treasure in treasures_data:
            if treasure["rarity"] == "common":
                treasures_weights.append((treasure, 60))
            elif treasure["rarity"] == "rare":
                treasures_weights.append((treasure, 30))
            elif treasure["rarity"] == "superrare":
                treasures_weights.append((treasure, 10))
        choice_result = choice(treasures_weights,count=3)

        treasures = []
        store = TStore()
        for data in choice_result:
            treasures.append((store.inst(data["tag"]),data["rarity"]))

        #お宝選択UI
        enter(self.ui.select_treasure,args=[treasures],max_num=3,is_info=True)