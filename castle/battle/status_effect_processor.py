from common import enter,prob

class StatusEffectProcessor:
    def __init__(self,player,enemy,ui,battle_class):
        self.player = player
        self.enemy = enemy
        self.master = None
        self.target = None
        self.ui = ui
        self.battle_class = battle_class
        self.message = []

    #uiを表示
    def view_ui(self):
        if len(self.message) == 0:
            return
        elif len(self.message) <= 6:
            enter(self.ui.free,args=[self.message])
        else:
            for i in range(len(self.message) // 6 + 1):
                enter(self.ui.free,args=[self.message[i:i+6]])
        self.reset_message()

    #messageを初期化
    def reset_message(self):
        self.message.clear()

    def add_message(self,message):
        self.message.append(message)

    def set_master_and_target(self,master):
        self.master = self.player if master is self.player else self.enemy
        self.target = self.enemy if master is self.player else self.player

    #ダメージ
    def damage(self,damage,target,master):
        self.set_master_and_target(master)

        targets = []
        if target == 's':
            targets = [self.master]
        elif target == 'o':
            targets = [self.target]
        else:
            targets = [self.master,self.target]
        
        for _target in targets:
            #技が命中
            if damage <= 0:
                self.message.append(f"{_target.name}はダメージを受けていない")
            else:
                self.message.append(f"{_target.name}は{damage}のダメージ")
                _target.damage(damage)
        
    #状態変化を付与
    def give_effects(self,effect_data,master):
        self.set_master_and_target(master)
        
        targets = []
        if effect_data.target == 's':
            targets = [self.master]
        elif effect_data.target == 'o':
            targets = [self.target]
        else:
            targets = [self.master,self.target]
        
        for _target in targets:
            #失敗 確率計算
            if prob(100 - effect_data.acc):
                continue
            
            #生成して付与対象と発生元を登録
            _effect = effect_data.instance_effect()
            master = _target
            source = "s" if _target == self.master else "o"
            _effect.set_master_and_source(master,source)
            #バトルクラスを登録
            _effect.set_battle_class(self.battle_class)
            
            #すでに付与されている場合
            if _target.status_effects.has_effect(effect_class=effect_data.effect):
                #レベルの要素を持つ場合
                if _effect.level is not None:
                    #レベルが最大ではない時は強化
                    print(_target.status_effects.get_effect(effect_class=effect_data.effect).level)
                    if _target.status_effects.get_effect(effect_class=effect_data.effect).level < 5:
                        self.message.append(f"{_target.name}の{_effect.name}状態が強化された")
                        _target.status_effects.level_up(effect_data.effect,_effect.level)
                    #レベル最大時は何も起こらない
                    else:
                        self.message.append(f"{_effect.name}状態はこれ以上強化できない")
                #残りターンのみの要素を持つ場合
                elif _effect.turn is not None:
                    self.message.append(f"{_target.name}はすでに{_effect.name}状態になっている")
                #状態定義ミス
                else:
                    raise ValueError(f"ターン,レベル共にNoneになっています\n状態名:{_effect.name}")
            #まだ付与されていない場合
            else:
                self.message.append(f"{_target.name}は{_effect.name}状態になった")
                _target.status_effects.add_effect(_effect)

    #状態を解除
    def remove_effect(self,effect,master):
        self.set_master_and_target(master)
        self.message.append(f"{self.master.name}の{effect.name}の効果が消えた")
        self.master.status_effects.remove_effect(effect)
    
    #HP回復
    def recovey_hp(self,value,target,master):
        self.set_master_and_target(master)

        targets = []
        if target == 's':
            targets = [self.master]
        elif target == 'o':
            targets = [self.target]
        else:
            targets = [self.master,self.target]
            
        for _target in targets:
            #HP回復
            self.message.append(f"{_target.name}のHPは{value}回復した")
            _target.recover_hp(value)
    
    #ST回復
    def recovey_st(self,value,target,master):
        self.set_master_and_target(master)

        targets = []
        if target == 's':
            targets = [self.master]
        elif target == 'o':
            targets = [self.target]
        else:
            targets = [self.master,self.target]
            
        for _target in targets:
            #ST回復
            self.message.append(f"{_target.name}のSTは{value}回復した")
            _target.recover_st(value)
    