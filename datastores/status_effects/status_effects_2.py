from .base_status_effect import BaseStatusEffect
from .status_effect_data import StatusEffectData as SED
from common import prob

#石化
class Petrification(BaseStatusEffect):
    def __init__(self,turn,level):
        super().__init__(
            name = "石化",
            turn = turn,
            category = "debuff"
        )
        self.set_modifier(df=1,md=1)
        self.set_info("防御+1,魔防+1","行動不能")

#感染
class Infected(BaseStatusEffect):
    def __init__(self,turn,level):
        super().__init__(
            name = "感染",
            turn = turn,
            level = level,
            category = "debuff"
        )
        self.set_modifier(at=-1)
        self.set_info("攻撃-1","自分が技を使用する時、使用する技が[15×Lv]%の確率で「攻撃」に変化する")
    #効果処理
    def process_effect(self):
        #感染状態が発動するかチェック
        if self.master.moves.before_move is not None and self.master.moves.before_move.name != "攻撃":
            return prob(15 * self.level)  # [10%×Lv]の確率で再度行動

#鈍感
class Insensitive(BaseStatusEffect):
    def __init__(self,turn,level):
        super().__init__(
            name = "鈍感",
            turn = turn,
            category = "mixed"
        )
        self.set_info("自分の能力変化の影響をうけない")
        
#蘇生
class Revive(BaseStatusEffect):
    def __init__(self,turn,level):
        super().__init__(
            name = "蘇生",
            level = level,
            category = "buff"
        )
        self.set_info("HPが0になった時、HP[10×Lv]%で復活し、この状態を解除する")
    #死亡時
    def on_dead(self):
        self.sep.add_message(f"{self.master.name}の{self.name}の効果")
        self.master.is_dead = False
        value = (self.master.stats.max_hp * 10 * self.level) // 100
        self.sep.recovey_hp(value,'s',self.master)
        self.sep.remove_effect(effect=self,master=self.master)



