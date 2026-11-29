from .base_status_effect import BaseStatusEffect

#-- 1階 --#

#--連撃状態--#
class ConsecutiveAttacks(BaseStatusEffect):
    def __init__(self,turn,level):
        super().__init__(
            name = "連撃",
            level = level
            )
        self.set_info("物理技使用後、[10%×Lv]の確率でもう一度","行動できる")