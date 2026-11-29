from .base_status_effect import BaseStatusEffect

#--ためる--#
class PowerCharge(BaseStatusEffect):
    def __init__(self,turn,level):
        super().__init__(
            name = "ためる",
            level = level
            )
        self.set_info("攻撃+[1×Lv]",
                      "物理技を使用すると効果を失う")

