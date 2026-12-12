from .status_effects.test import PowerCharge
from .status_effects.slime import Hardening
from .status_effects.goblin import Blindness,Enraged
from .status_effects.treasures import ConsecutiveAttacks,SneakABite,FlameFist

class StatusEffectDataStore:
    def __init__(self):
        self.status_effects_data = {
            #テスト
            "power_charge":PowerCharge,         #チャージ
            
            #スライム
            "hardening":Hardening,              #硬化
        
            #ゴブリン
            "blindness":Blindness,              #盲目
            "enraged":Enraged,                  #怒り

            #お宝
            "consecutive_attacks":ConsecutiveAttacks,       #連撃
            "sneak_a_bite":SneakABite,                      #つまみ食い
            "flame_fist":FlameFist                          #炎の拳
        }

    #-指定状態を生成-#
    def inst(self,effect_tag,*args):
        if effect_tag in self.status_effects_data:
            if args:
                return self.status_effects_data[effect_tag](*args)
            return self.status_effects_data[effect_tag]()
        else:
            raise ValueError(f"状態:'{effect_tag}' はリストに存在しません。")

    #-指定状態を取得-#
    def get_class(self,effect_tag):
        result = self.status_effects_data.get(effect_tag)
        if result is None:
            raise ValueError(f"状態:'{effect_tag}' はリストに存在しません。")
        return result
