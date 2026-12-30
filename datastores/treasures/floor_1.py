from .base_treasures import BaseTreasure,SED
from .base_treasures import StatsChangeValue as SCV

#-- ↓ トレジャーハント ↓ --#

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
            effects = [SED(tag="consecutive_attacks",target='s',acc=100,level=1)]
            )
        self.set_info("戦闘開始時[連撃(Lv1)]を自分に付与")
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

#-- ↓ イベント ↓ --#

#荒削りのこん棒
class RoughHewnClub(BaseTreasure):
    def __init__(self):
        super().__init__(
            name = "荒削りのこん棒",
            stats = SCV(at=20,df=10,sp=-20)
            )
        self.set_info("装備品:攻撃+20,防御+10,俊敏-20")

#非常食
class EmergencyRation(BaseTreasure):
    def __init__(self):
        super().__init__(
            name = "非常食",
            effects = [SED(tag="sneak_a_bite",target='s',acc=100,level=1)]
        )
        self.set_info("戦闘開始時[つまみ食い(Lv1)]を自分に付与")
    #--戦闘開始イベント--#
    def on_start_battle(self):
        #状態変化を付与
        self.add_status_effect(self.effects)

#炎のチャーム
class FlameCharm(BaseTreasure):
    def __init__(self):
        super().__init__(
            name = "炎のチャーム",
            effects = [SED(tag="flame_fist",target='s',acc=100,level=1)]
        )
        self.set_info("戦闘開始時[炎の拳(Lv1)]を自分に付与")
    #--戦闘開始イベント--#
    def on_start_battle(self):
        #状態変化を付与
        self.add_status_effect(self.effects)

#闇討ちの呪玉
class AmbushOrb(BaseTreasure):
    def __init__(self):
        super().__init__(
            name = "闇討ちの呪玉"
        )
        self.set_info("休憩部屋でHPの回復量が5%減少")

#テスト用
class TestTreasure(BaseTreasure):
    def __init__(self):
        super().__init__(
            name = "お宝テスト",
            effects = [SED(tag="infected",target='s',acc=100,turn=5,level=5)]
            )
        self.set_info("テスト用")
    #--戦闘開始イベント--#
    def on_start_battle(self):
        #状態変化を付与
        self.add_status_effect(self.effects)