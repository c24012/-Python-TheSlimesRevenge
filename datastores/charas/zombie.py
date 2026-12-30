import random
from common import choice
from .base_chara import BaseChara,BaseStats,BaseModifiers,BaseStatusEffects,BaseMoves

#--キャラクラス--#
class Zombie(BaseChara):
    def __init__(self):
        super().__init__()
        self.name = "ゾンビ"						#キャラ名
        self.stats = Stats()					    #能力値
        self.modifiers = Modifiers()				#能力変化
        self.status_effects = StatusEffects()		#状態変化
        self.moves = Moves()						#技
        self.encount_ms = "ゆっくりこちらに向かってくる"	 #エンカウントメッセージ

    #次の技選択予定
    def set_planned_move(self,player,turn):
        moves = {"攻撃":7,"かぶりつく":5,"無痛":4,"不死身の舞":4,"休憩":0}

        #1ターン目は不死身の舞確定
        if turn == 1:
            self.planned_move = {"不死身の舞":100}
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
            hp = 80,		#HP(体力)
            st = 10,		#ST(スタミナ)
            at = 25,		#攻撃
            df = 20,		#防御
            mg = 5,			#魔法
            md = 5,			#魔防
            sp = 10,		#俊敏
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
            "attack",               #攻撃
            "gnaw",                 #かぶりつく
            "painless",             #無痛
            "dance_of_immortality", #不死身の舞
            "rest"                  #休憩
            ])
