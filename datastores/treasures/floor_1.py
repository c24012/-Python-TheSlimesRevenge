from .base_treasures import BaseTreasure
from .base_treasures import StatusEffectForTreasure as SEFT
from .base_treasures import StatsChangeValue as SCV

#錆びたナイフ
class RustedKnife(BaseTreasure):
    def __init__(self):
        super().__init__(
            name = "錆びたナイフ",
            stats = SCV(at=10)
            )
        self.set_info("装備品:攻撃+10")
        
#折れかけの杖
class BrokenWand(BaseTreasure):
    def __init__(self):
        super().__init__(
            name = "折れかけの杖",
            stats = SCV(mg=10,md=5)
            )
        self.set_info("装備品:魔法+10,魔防+5")
        
#汚れた布
class DirtyCloth(BaseTreasure):
    def __init__(self):
        super().__init__(
            name = "汚れた布",
            stats = SCV(df=10,md=5)
            )
        self.set_info("装備品:防御+10,魔防+5")
        
#軽い石
class LightStone(BaseTreasure):
    def __init__(self):
        super().__init__(
            name = "軽い石",
            stats = SCV(at=6,df=6,sp=10)
            )
        self.set_info("装備品:攻撃+6,防御+6,俊敏+10")
        
#連鎖の輪
class BraceletOfChains(BaseTreasure):
    def __init__(self):
        super().__init__(
            name = "連鎖の輪",
            effects = [SEFT(name="consecutive_attacks",target='s',acc=100,level=1)]
            )
        self.set_info("戦闘開始時 連撃(Lv1) を自分に付与")
    #--戦闘開始イベント--#
    def on_start_battle(self):
        #状態変化を付与
        self.add_status_effect(self.effects)

#古びた図鑑
class OldEncyclopedia(BaseTreasure):
    def __init__(self):
        super().__init__(
            name = "古びた図鑑",
            )
        self.set_info("戦闘前にモンスター名を確認できる")