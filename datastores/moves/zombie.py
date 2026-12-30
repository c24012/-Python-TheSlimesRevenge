from .base_move import BaseMove,SED

#--かぶりつく--#
class Gnaw(BaseMove):
    def __init__(self):
        super().__init__(
            name = "かぶりつく",
            category = "physical",
            power = 50,
            acc = 100,
            st = 3,
            effects = [SED(tag="infected",target='o',acc=50,turn=5,level=1)],
            target = 'o'
            )
        self.set_info("確率50%で相手に[感染(Lv1:5ターン)]を付与する")
        
#--無痛--#
class Painless(BaseMove):
    def __init__(self):
        super().__init__(
            name = "無痛",
            category = "special",
            st = 2,
            effects = [SED(tag="insensitive",target='s',acc=100,turn=3)]
            )
        self.set_info("自分に[鈍感(3ターン)]を付与する")
        
#--不死身の舞--#
class DanceOfImmortality(BaseMove):
    def __init__(self):
        super().__init__(
            name = "不死身の舞",
            category = "special",
            st = 8,
            effects = [SED(tag="revive",target='s',acc=100,level=1)]
            )
        self.set_info("自分に[蘇生(Lv1)]を付与する")
        





    

