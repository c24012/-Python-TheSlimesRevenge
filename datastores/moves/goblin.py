from .base_move import BaseMove,SED

#--飛びかかる--#
class Pounce(BaseMove):
    def __init__(self):
        super().__init__(
            name = "飛びかかる",
            category = "physical",
            power = 130,
            acc = 80,
            st = 4,
            target = 'o'
            )
        self.set_info("勢いよく飛びかかって攻撃する")
        
#--砂かけ--#
class SandAttack(BaseMove):
    def __init__(self):
        super().__init__(
            name = "砂かけ",
            category = "physical",
            power = 30,
            acc = 100,
            st = 3,
            target = 'o',
            effects = [SED(tag="blindness",target='o',acc=70,turn=3)]
            )
        self.set_info("確率70%で相手に[盲目(3ターン)]を付与する")
        
#--挑発--#
class Taunt(BaseMove):
    def __init__(self):
        super().__init__(
            name = "挑発",
            category = "special",
            st = 2,
            effects = [SED(tag="enraged",target='o',turn=3)]
            )
        self.set_info("相手に[怒り(3ターン)]を付与する")
        





    

