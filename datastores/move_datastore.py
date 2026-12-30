from .moves.common import Attack,Rest,Observe
from .moves.slime import Guard
from .moves.goblin import Pounce,SandAttack,Taunt
from .moves.cockatrice import Fire,PoisonSting,PetrifyingScream
from .moves.zombie import Gnaw,Painless,DanceOfImmortality

class MoveDataStore:
    def __init__(self):
        self.moves_data = {
            #共通技
            "attack":Attack,            #攻撃
            "rest":Rest,                #休憩
            "observe":Observe,          #様子を見る
            #スライム
            "guard":Guard,              #防御
            #ゴブリン
            "pounce":Pounce,            #飛びかかる
            "sand_attack":SandAttack,   #砂かけ
            "taunt":Taunt,              #挑発
            #コカトリス
            "fire":Fire,                            #ファイヤ
            "poisonSting":PoisonSting,              #毒づき
            "petrifying_scream":PetrifyingScream,   #石化の叫び
            #ゾンビ
            "gnaw":Gnaw,                                #かぶりつく
            "painless":Painless,                        #無痛
            "dance_of_immortality":DanceOfImmortality   #不死身の舞
        }
    
    #-指定技を生成-#
    def inst(self,move_tag,*args):
        if move_tag in self.moves_data:
            if args:
                return self.moves_data[move_tag](*args)
            return self.moves_data[move_tag]()
        else:
            raise ValueError(f"技:'{move_tag}' はリストに存在しません。")

    #-指定技クラスを取得-#
    def get_class(self,move_tag):
        result = self.moves_data.get(move_tag)
        if result is None:
            raise ValueError(f"技:'{move_tag}' はリストに存在しません。")
        return result
    
