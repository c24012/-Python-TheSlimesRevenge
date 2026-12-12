class BaseStatusEffect:
    def __init__(self,name,turn=None,level=None):
        self.name = name
        self.turn = turn
        self.level = level
        self.source = None
        self.info = []
        self.bc = None    #戦闘クラス
        self.set_modifier()
             
    #能力変化登録
    def set_modifier(self,at=0,df=0,mg=0,md=0,sp=0):
        self.modifier = {"at":at,"df":df,"mg":mg,"md":md,"sp":sp}
        
    #詳細説明登録
    def set_info(self,*texts):
        self.info = texts
        
    #発生元を登録
    def set_source(self,source):
        self.source = source

    #--戦闘クラス登録--#
    def set_battle_class(self,battle_clase):
        self.bc = battle_clase
        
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
    
    #ターン開始
    def on_turn_start(self):
        pass
    #ターン終了
    def on_turn_end(self):
        pass
    #自分のターン開始
    def on_action_start(self):
        pass
    #自分のターン終了
    def on_action_end(self):
        pass