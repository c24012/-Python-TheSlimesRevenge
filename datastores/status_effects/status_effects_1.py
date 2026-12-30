from .base_status_effect import BaseStatusEffect
from .status_effect_data import StatusEffectData as SED
from common import prob

#硬化状態
class Hardening(BaseStatusEffect):
    def __init__(self,turn,level):
        super().__init__(
            name = "硬化",
            turn = turn,
            category = "buff"
            )
        self.set_info("受けるダメージを70%軽減","技のダメージを受けた時、この状態を解除する")
    #技のダメージを受けた時
    def on_move_damage(self):
        self.sep.remove_effect(effect=self,master=self.master)

#盲目状態
class Blindness(BaseStatusEffect):
    def __init__(self,turn,level):
        super().__init__(
            name = "盲目",
            turn = turn,
            category = "debuff"
            )
        self.set_info("技の命中が30%低下")
    #効果処理
    def process_effect(self):
        return prob(30)
       
#怒り状態
class Enraged(BaseStatusEffect):
    def __init__(self,turn,level):
        super().__init__(
            name = "怒り",
            turn = turn,
            category = "mixed"
            )
        self.set_modifier(at=1,df=-1,md=-1)
        self.set_info("攻撃+1,防御-1,魔防-1")

#ためる
class PowerCharge(BaseStatusEffect):
    def __init__(self,turn,level):
        super().__init__(
            name = "ためる",
            level = level,
            category = "buff"
            )
        self.set_info("攻撃+[1×Lv]","物理技を使用すると効果を失う")

#連撃状態
class ConsecutiveAttacks(BaseStatusEffect):
    def __init__(self,turn,level):
        super().__init__(
            name = "連撃",
            level = level,
            category = "buff"
            )
        self.set_info("物理技使用後、[10xLv]%の確率でもう一度行動できる。")
    #効果処理
    def process_effect(self):
        #連撃状態が発動するかチェック
        if self.master.moves.before_move is not None and self.master.moves.before_move.category == "physical":
            return prob(10 * self.level)  # [10%×Lv]の確率で再度行動

#つまみ食い
class SneakABite(BaseStatusEffect):
    def __init__(self,turn,level):
        super().__init__(
            name = "つまみ食い",
            level = level,
            category = "buff"
        )
        self.set_info("行動開始時、HPが1/4以下の時にHPを[10xLv]%回復し、この状態を解除する。")
    #自分のターン開始時
    def on_action_start(self):
        #HPが1/4以下の場合、回復
        if self.master.stats.hp <= self.master.stats.max_hp // 4:
            self.sep.add_message(f"{self.master.name}の{self.name}の効果")
            self.sep.recovey_hp(int(self.master.stats.max_hp * 0.1 * self.level),target="s",master=self.master)
            self.sep.remove_effect(effect=self,master=self.master)

#炎の拳
class FlameFist(BaseStatusEffect):
    def __init__(self,turn,level):
        super().__init__(
            name = "炎の拳",
            level = level,
            effects = [SED(tag="burn",target='o',acc=100,turn=2)],
            category = "buff"
        )
        self.set_info("技[攻撃]で敵にダメージを与えた際に[20xLv]%の確率で敵に[やけど(2ターン)]を付与。")
    #攻撃時
    def on_attack(self):
        if self.master.moves.before_move.name == "攻撃":
            if prob(20 * self.level):
                self.sep.add_message(f"{self.master.name}の{self.name}の効果")
                for _effect in self.effects:
                    self.sep.give_effects(_effect,master=self.master)

#火傷
class Burn(BaseStatusEffect):
    def __init__(self,turn,level):
        super().__init__(
            name = "火傷",
            turn = turn,
            category = "debuff"
        )
        self.set_modifier(df=-1)
        self.set_info("防御-1","行動終了時、最大HP4%分のダメージを受ける")
    #自分のターン終了時
    def on_action_end(self):
        #HPを減少
        self.sep.add_message(f"{self.master.name}の{self.name}の効果")
        value = int(self.master.stats.max_hp * 0.04)
        self.sep.damage(value,target='s',master=self.master)

#眠り
class Sleep(BaseStatusEffect):
    def __init__(self,turn,level):
        super().__init__(
            name = "眠り",
            turn = turn,
            category = "debuff"
        )
        self.set_modifier(df=-1,md=-1)
        self.set_info("防御-1,魔防-1","行動不能","技のダメージを受けた時、この状態を解除する")
    #技のダメージを受けた時
    def on_move_damage(self):
        self.sep.remove_effect(effect=self,master=self.master)

#毒
class Poison(BaseStatusEffect):
    def __init__(self,turn,level):
        super().__init__(
            name = "毒",
            turn = turn,
            category = "debuff"
        )
        self.set_modifier(df=-1)
        self.set_info("行動終了時、最大HP6%分のダメージを受ける")
    #自分のターン終了時
    def on_action_end(self):
        #HPを減少
        self.sep.add_message(f"{self.master.name}の{self.name}の効果")
        value = int(self.master.stats.max_hp * 0.06)
        self.sep.damage(value,target='s',master=self.master)

