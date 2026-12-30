from common import enter,load_json,choice
from .treasure_hunt_ui import TreasureHuntUI
from datastores.treasures_datastore import TreasuresDataStore as TStore

class TreasureHunt:
    def __init__(self,player,floor):
        self.player = player
        self.floor = floor
        self.ui = TreasureHuntUI(player,floor)
        self.treasures = []
        self.start()
        
    def start(self):
        #導入UI
        #enter(self.ui.start_treasure_hunt)
        #抽選
        self.choices_treasure()
        #選択
        self.select_treasure()

    #--お宝の抽選--#
    def choices_treasure(self):
        treasures_data = load_json(f"loot_tables/floors/floor_{self.floor}.json")["treasures"]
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

        store = TStore()
        for data in choice_result:
            self.treasures.append((store.inst(data["tag"]),data["rarity"]))

    #--お宝の選択--#
    def select_treasure(self):
        #お宝選択UI
        result = enter(self.ui.select_treasure,args=[self.treasures],max_num=3,is_info=True)

        #文字列
        if isinstance(result,str):
            # *n: 詳細へ
            if result[0] == '*':
                self.treasure_info(self.treasures[int(result[1]) - 1][0])
        # 数値
        else:
            self.got_a_treasure(self.treasures[result-1][0])

    #お宝を取得
    def got_a_treasure(self,treasure):
        #プレイヤーのお宝リストに選択したお宝を追加
        self.player.treasures.add_treasure(treasure)
        #お宝入手UI
        enter(self.ui.got_a_treasure,args=[treasure])

    #--お宝詳細--#
    def treasure_info(self,treasure):
        #付与する状態の数を取得
        effect_cocunt = 0 if treasure.effects is None else len(treasure.effects)

        #UI表示
        result = enter(self.ui.treasure_info, max_num=effect_cocunt, args=[treasure] ,is_next=True)
        # 数値
        if isinstance(result,int):
            # 1∼2:付与する状態の詳細確認へ
            if 1 <= result <= 2:
                effect = treasure.effects[result-1]
                self.status_effect_info_from_treasure(effect,treasure)
            else:
                #お宝確認にもどる
                self.select_treasure()
        else:
            #お宝確認にもどる
            self.select_treasure()

    #--お宝の付与状態詳細--#
    def status_effect_info_from_treasure(self,effect,treasure):
        _effect = effect.instance_effect()
        #付与する状態の数を取得
        effect_cocunt = 0 if _effect.effects is None else len(_effect.effects)

        #UI表示
        result = enter(self.ui.status_effect_info_from_treasure,max_num=effect_cocunt,args=[effect])
        # 数値
        if isinstance(result,int):
            # 1∼2:付与する状態の詳細確認へ
            if 1 <= result <= 2:
                self.status_effect_info_from_treasure(_effect.effects[result-1],treasure)
            else:
                #お宝詳細にもどる
                self.treasure_info(treasure)
        else:
            #お宝詳細にもどる
            self.treasure_info(treasure)