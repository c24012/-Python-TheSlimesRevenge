import random
from common import choice
from .base_chara import BaseChara,BaseStats,BaseModifiers,BaseStatusEffects,BaseMoves

#--キャラクラス--#
class HornedRabbit(BaseChara):
    def __init__(self):
        super().__init__()
        self.name = "ホーンラビット"			#キャラ名
        self.stats = Stats()				#能力値
        self.modifiers = Modifiers()			#能力変化
        self.status_effects = StatusEffects()		#状態変化
        self.moves = Moves()				#技
        self.encount_ms = "こちらをじっと見つめている"	#エンカウントメッセージ

    #次の技選択予定
    def set_planned_move(self,player,turn):
        moves = {"攻撃":7,"突進":5,"高速移動":4,"準備運動":4,"休憩":0}

        #1ターン目は不死身の舞確定
        if turn == 1:
            self.planned_move = {"準備運動":100}
            return
        #自身が鈍感状態だと選ばれない
        if self.status_effects.has_effect(effect_name="鈍感"):
            moves["無痛"] = 0
        #STが1/4以下の場合,休憩の確率上昇
        if self.stats.st <= self.stats.max_st // 4:
            moves["休憩"] = 7
        #STが半分以下の場合,休憩を追加
        elif self.stats.st <= self.stats.max_st // 2:
            moves["休憩"] = 4
        #ST不足の技は除外
        self.exclude_move_list(moves)
        #ガンマ分布化
        self.planned_move = self.generate_move_probabilities(moves)
        
    #行動AI
    def action(self,player):
        if self.planned_move is None:
            self.set_planned_move(player)
        #ランダムに技を選択
        selected_move = self.moves.get_move(choice(self.planned_move))
        #最後に使用した技として登録
        self.moves.set_before_move(selected_move)
        self.planned_move = None
        return selected_move
        
        
#--ステータス--#
class Stats(BaseStats):
    def __init__(self):
        super().__init__(
            hp = 130,		#HP(体力)
            st = 10,		#ST(スタミナ)
            at = 30,		#攻撃
            df = 10,		#防御
            mg = 15,		#魔法
            md = 10,		#魔防
            sp = 25,		#俊敏
            )

#--能力変化--#
class Modifiers(BaseModifiers):
    pass

#--状態変化--#
class StatusEffects(BaseStatusEffects):
    pass

#--技--#
class Moves(BaseMoves):
    def __init__(self):
        super().__init__([
            "attack",		#攻撃
            "ram",		    #突進
            "haste",		#高速移動
            "warm_up",		#準備運動
            "rest"		    #休憩
            ])
