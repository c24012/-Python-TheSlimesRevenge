from .base_chara import BaseChara,BaseStats,BaseModifiers,BaseStatusEffects,BaseMoves,BaseTreasures

#--キャラクラス--#
class Slime(BaseChara):
    def __init__(self,name="スライム"):
        super().__init__()
        self.name = name						#キャラ名
        self.stats = Stats()					#能力値
        self.modifiers = Modifiers()			#能力変化
        self.status_effects = StatusEffects()	#状態変化
        self.moves = Moves()					#技
        #スライム限定
        self.base_stats = Stats()
        self.treasures = Treasures()			#お宝
        
    #装備品の能力値変化を計算
    def calculate_treasures_stats(self):
        result_stats = self.treasures.get_all_stats()
        for key,value in result_stats.items():
            self.stats.set_state(key,self.base_stats.get_state(key) + value)
            
    #装備品の能力値変化値を取得
    def get_treasures_stats(self):
        return self.treasures.get_all_stats()
        
        
#--ステータス--#
class Stats(BaseStats):
    def __init__(self):
        super().__init__(
            hp = 100,		#HP(体力)
            st = 10,		#ST(スタミナ)
            at = 10,		#攻撃
            df = 10,		#防御
            mg = 10,		#魔法
            md = 10,		#魔防
            sp = 10,		#俊敏
            )

#--能力変化--#
class Modifiers(BaseModifiers):
    pass

#--状態変化--#
class StatusEffects(BaseStatusEffects):
    pass

#--技--#
class Moves(BaseMoves):
    def __init__(self):
        super().__init__([
            "attack",       #攻撃
            "guard",        #防御
            "rest"          #休憩
            ])

#--お宝--#
class Treasures(BaseTreasures):
    def __init__(self):
        super().__init__([
            "flame_charm",
            "emergency_ration",
            "bracelet_of_chains"
            ])
        



