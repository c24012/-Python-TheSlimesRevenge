from .treasures.floor_1 import TestTreasure
from .treasures.floor_1 import RustedKnife,BrokenWand,DirtyCloth,LightStone,BraceletOfChains,OldEncyclopedia,RoughHewnClub,EmergencyRation,FlameCharm,AmbushOrb

class TreasuresDataStore:
    def __init__(self):
        self.treasures_data = {
            #テスト
            "test":TestTreasure,
            #--1階--#
            #採集
            "rusted_knife":RustedKnife,                 #錆びたナイフ
            "broken_wand":BrokenWand,                   #折れかけの杖
            "dirty_cloth":DirtyCloth,                   #汚れた布
            "light_stone":LightStone,                   #軽い石
            "bracelet_of_chains":BraceletOfChains,      #連鎖の輪
            "old_encyclopedia":OldEncyclopedia,         #古びた図鑑
            #探索
            "rough_hewn_club":RoughHewnClub,            #荒削りのこん棒
            "emergency_ration":EmergencyRation,         #非常食
            "flame_charm":FlameCharm,                   #炎のチャーム
            "ambush_orb":AmbushOrb,                     #闇討ちの呪玉

            #2階

        }

    #-指定お宝を生成-#
    def inst(self,treasure_tag,*args):
        if treasure_tag in self.treasures_data:
            if args:
                return self.treasures_data[treasure_tag](*args)
            return self.treasures_data[treasure_tag]()
        else:
            raise ValueError(f"Treasure '{treasure_tag}' not found in TreasuresDataStore.")

    #-指定お宝クラスを取得-#
    def get_class(self,treasure_tag):
        result = self.treasures_data.get(treasure_tag)
        if result is None:
            raise ValueError(f"状態 '{treasure_tag}' はリストに存在しません。")
        return result
    

