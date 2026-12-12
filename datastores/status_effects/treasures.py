from .base_status_effect import BaseStatusEffect

#-- 1階 --#

#連撃状態
class ConsecutiveAttacks(BaseStatusEffect):
    def __init__(self,turn,level):
        super().__init__(
            name = "連撃",
            level = level
            )
        self.set_info("物理技使用後、[10%×Lv]の確率でもう一度","行動できる。")

#つまみ食い
class SneakABite(BaseStatusEffect):
    def __init__(self,turn,level):
        super().__init__(
            name = "つまみ食い",
            level = level
        )
        self.set_info("ターン開始時、自分のHPが1/4以下の場合、","HPを[10%×Lv]回復する。効果を発動するとこの状態は","解除される")
    def on_action_start(self):
        player = self.bc.player
        if player.stats.hp <= player.stats.max_hp // 4:
            self.bc.mp.recovey_hp(int(player.stats.max_hp * 0.1 * self.level),target="s",is_player=True)
            self.bc.player.status_effects.remove_effect(self)

#炎の拳
class FlameFist(BaseStatusEffect):
    def __init__(self,turn,level):
        super().__init__(
            name = "炎の拳",
            level = level
        )
        self.set_info("技[攻撃]で敵にダメージを与えた際に","[20%×Lv]の確率で敵に やけど(2ターン) を付与。")