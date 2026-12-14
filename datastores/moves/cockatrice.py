from .base_move import BaseMove,SED

#--ファイア--#
class Fire(BaseMove):
    def __init__(self):
        super().__init__(
            name = "ファイア",
            category = "magical",
            power = 60,
            st = 3,
            effects = [SED(tag="burn",target='o',acc=30,turn=3)],
            target = 'o'
            )
        self.set_info("確率30%で相手に[火傷(3ターン)]を付与する")
        
#--毒づき--#
class PoisonSting(BaseMove):
    def __init__(self):
        super().__init__(
            name = "毒づき",
            category = "physical",
            power = 30,
            acc = 100,
            st = 3,
            target = 'o',
            effects = [SED(tag="poison",target='o',acc=50,turn=2)]
            )
        self.set_info("確率50%で相手に[毒(2ターン)]を付与する")
        
#--石化の叫び--#
class PetrifyingScream(BaseMove):
    def __init__(self):
        super().__init__(
            name = "石化の叫び",
            category = "special",
            st = 4,
            effects = [SED(tag="petrification",target='o',acc=50,turn=2)]
            )
        self.set_info("確率50%で相手に[石化(2ターン)]を付与する")
        





    

