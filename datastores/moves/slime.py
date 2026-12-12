from .base_move import BaseMove,SED

#--防御--#
class Guard(BaseMove):
    def __init__(self):
        super().__init__(
            name = "防御",
            category = "special",
            effects = [SED(tag="hardening",target='s',acc=100,turn=1)]
            )
        self.set_info("自分に 硬化(1ターン) を付与する")
