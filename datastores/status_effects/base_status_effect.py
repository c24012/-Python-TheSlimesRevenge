from common import split_text,text_width

class BaseStatusEffect:
    def __init__(self,name,turn=None,level=None,effects=None,category=None):
        self.name = name
        self.turn = turn
        self.level = level
        self.effects = effects
        self.category = category #強化:buff,弱化:debuff,複合:mixed,無し:None
        self.master = None
        self.source = None
        self.info = []
        self.sep = None    #状態付与と回復
        self.player = None
        self.enemy = None
        self.battle_turn = 0
        self.set_modifier()

    #能力変化登録
    def set_modifier(self,at=0,df=0,mg=0,md=0,sp=0):
        self.modifier = {"at":at,"df":df,"mg":mg,"md":md,"sp":sp}
        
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
        
    #発生元を登録
    def set_master_and_source(self,master,source):
        self.master = master
        self.source = source

    #--戦闘クラス登録--#
    def set_battle_class(self,battle_class):
        self.sep = battle_class.sep
        self.player = battle_class.player
        self.enemy = battle_class.enemy
        self.battle_turn = battle_class.battle_turn
        
    #ターン経過
    def reduce_turn(self):
        if self.turn is not None:
            self.turn -= 1
            
    #残りターン取得
    def get_turn(self):
        return self.turn

    #レベル取得
    def get_level(self):
        return self.level
    
    #能力変化取得
    def get_modifier(self):
        return [self.modifier[x] for x in self.modifier]