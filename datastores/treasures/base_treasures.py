from common import split_text,text_width
from datastores.status_effect_datastore import StatusEffectDataStore as SEStore
from datastores.status_effects.status_effect_data import StatusEffectData as SED

class BaseTreasure:
    def __init__(self,name,stats=None,effects=None):
        self.name = name			#お宝名
        self.info = []				#効果説明文
        self.stats = stats			#ステータス変動値
        self.effects = effects		#戦闘時付与される状態変化
        self.battle_class = None    #戦闘クラス(戦闘時のみ使用)
        
    #詳細説明登録
    def set_info(self,*texts):
        self.info = []
        for text in texts:
            _info = []
            #1行の最大表示文字数46(全角23)文字
            if text_width(text) > 46:
                #46文字ごとに改行を挿入
                _info = split_text(text,max_length=44)
                #表示行数が4行を超えた場合は、それ以降を無視
                if len(self.info) >= 4:
                    self.info = self.info[:4]
            else:
                _info = [text]
            self.info += _info

    #--状態を付与(戦闘中のみ)--#
    def add_status_effect(self,effects):
        for _effect in effects:
            self.battle_class.sep.give_effects(_effect,self.battle_class.player)

    #-- ↓ 外部から呼び出す関数 ↓--#

    #--戦闘クラス登録--#
    def set_battle_class(self,battle_clase):
        self.battle_class = battle_clase

#お宝が持つ能力増減のデータ
class StatsChangeValue:
    def __init__(self,hp=0,st=0,at=0,df=0,mg=0,md=0,sp=0):
        self.hp = hp
        self.st = st
        self.at = at
        self.df = df
        self.mg = mg
        self.md = md
        self.sp = sp
        
    def get_state(self,name):
        return getattr(self,name)
    
    def get_all(self):
        return [self.hp,self.st,self.at,self.df,self.mg,self.md,self.sp]
    
        