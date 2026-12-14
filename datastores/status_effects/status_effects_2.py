from .base_status_effect import BaseStatusEffect
from .status_effect_data import StatusEffectData as SED
from common import prob

#石化
class Petrification(BaseStatusEffect):
    def __init__(self,turn,level):
        super().__init__(
            name = "石化",
            turn = turn
        )
        self.set_modifier(df=1,md=1)
        self.set_info("防御+1,魔防+1","行動不能")




