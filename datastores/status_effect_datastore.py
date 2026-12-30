from .status_effects.status_effects_1 import Hardening,Blindness,Enraged,PowerCharge,ConsecutiveAttacks,SneakABite,FlameFist,Burn,Sleep,Poison
from .status_effects.status_effects_2 import Petrification,Infected,Insensitive,Revive

class StatusEffectDataStore:
    def __init__(self):
        self.status_effects_data = {
            # グループ1
            "power_charge":PowerCharge,                 #チャージ
            "hardening":Hardening,                      #硬化
            "blindness":Blindness,                      #盲目
            "enraged":Enraged,                          #怒り
            "consecutive_attacks":ConsecutiveAttacks,   #連撃
            "sneak_a_bite":SneakABite,                  #つまみ食い
            "flame_fist":FlameFist,                     #炎の拳
            "burn":Burn,                                #火傷
            "sleep":Sleep,                              #眠り
            "poison":Poison,                            #毒
            # グループ2
            "petrification":Petrification,              #石化
            "infected":Infected,                        #感染
            "insensitive":Insensitive,                  #鈍感
            "revive":Revive,                            #蘇生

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
