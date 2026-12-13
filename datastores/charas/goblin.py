import random
from common import choice
from .base_chara import BaseChara,BaseStats,BaseModifiers,BaseStatusEffects,BaseMoves

#--キャラクラス--#
class Goblin(BaseChara):
    def __init__(self):
        super().__init__()
        self.name = "ゴブリン"						 #キャラ名
        self.stats = Stats()					    #能力値
        self.modifiers = Modifiers()				#能力変化
        self.status_effects = StatusEffects()		#状態変化
        self.moves = Moves()						#技
        self.encount_ms = "こん棒を振り回している"	 #エンカウントメッセージ

    #次の技選択予定
    def set_planned_move(self,player):
        moves = {"攻撃":8,"飛びかかる":2,"砂かけ":5,"挑発":5,"様子を見る":1,"休憩":0}

        #プレイヤーが怒り状態だと選ばれない
        if player.status_effects.has_effect(effect_name="怒り"):
            moves["挑発"] = 0
        #プレイヤーが盲目状態だと選ばれない
        if player.status_effects.has_effect(effect_name="盲目"):
            moves["砂かけ"] = 0
        #残り体力が1/3以下の場合、飛びかかるか様子を見るの確率上昇
        if self.stats.hp <= self.stats.max_hp // 3:
            moves["攻撃"] = 0
            moves["飛びかかる"] = 8
            moves["挑発"] = 1
            moves["砂かけ"] = 1
            moves["様子を見る"] = 6
        #STが1/4以下の場合,休憩の確率上昇
        if self.stats.st <= self.stats.max_st // 4:
            moves["休憩"] = 6
        #STが半分以下の場合,休憩を追加
        elif self.stats.st <= self.stats.max_st // 2:
            moves["休憩"] = 3

        #ST不足の技は除外
        self.exclude_move_list(moves)
        #ガンマ分布化
        self.planned_move = self.generate_move_probabilities(moves)
        print(self.planned_move)
        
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
            at = 15,		#攻撃
            df = 5,			#防御
            mg = 5,			#魔法
            md = 5,			#魔防
            sp = 15,		#俊敏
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
            "attack",          #攻撃
            "pounce",          #飛びかかる
            "sand_attack",     #砂かけ
            "taunt",           #挑発
            "observe",         #様子を見る
            "rest"             #休憩
            ])
