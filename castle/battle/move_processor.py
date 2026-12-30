import random
from common import enter,prob
from datastores.move_datastore import MoveDataStore as MStore

class MoveProcessor:
    def __init__(self,player,enemy,ui,battle_class):
        self.player = player
        self.enemy = enemy
        self.move = None
        self.user = None
        self.target = None
        self.ui = ui
        self.battle_class = battle_class
        self.message = []

    #uiを表示
    def view_ui(self):
        enter(self.ui.free,args=[self.message])

    #messageを初期化
    def reset_massage(self):
        self.message.clear()
        
    #技を使用
    def use_a_move(self,move,is_player):
        
        #messageの初期化
        self.reset_massage()

        self.player.calculate_stats()
        self.enemy.calculate_stats()

        self.move = move
        self.user = self.player if is_player else self.enemy

        #感染状態 発動条件
        if self.user.status_effects.activate_effect("infected"):
            self.message.append(f"{self.user.name}の感染の効果が発動した")
            self.move = MStore().inst("attack")

        #使用技を発動者に記録
        self.user.moves.set_before_move(move)
        
        self.target = self.enemy if is_player else self.player
        self.message.append(f"{self.user.name}の{self.move.name}！")
        
        targets = []
        if self.move.target == 's':
            targets = [self.user]
        elif self.move.target == 'o':
            targets = [self.target]
        else:
            targets = [self.user,self.target]

        for _target in targets:
            self.target = _target
            is_hit = False
            if self.move.category == "physical":
                is_hit = self.physical_move()
            elif self.move.category == "magical":
                is_hit = self.magical_move()
            else:
                is_hit = self.special_move()
                
            #命中後処理
            if is_hit:
                #技の状態変化付与
                if self.move.effects is not None:
                    for _effect in self.move.effects:
                        self.give_effects(_effect)
                #体力回復
                if self.move.rec_hp is not None:
                    self.recovey_hp(self.move.rec_hp[0],self.move.rec_hp[1])
                #スタミナ回復
                if self.move.rec_st is not None:
                    self.recovey_st(self.move.rec_st[0],self.move.rec_st[1])

                #技命中イベント発火
                _target.status_effects.event_trigger("on_be_attacked")
                self.user.status_effects.event_trigger("on_attack")

        #UI表示
        self.view_ui()
        self.battle_class.sep.view_ui()
        
    #物理技
    def physical_move(self):
        damage = self.calculate_damage(self.user.final_stats.at,self.target.final_stats.df)
        #回避可能か
        can_be_dodged = True

        #眠り状態 回避不可
        if self.target.status_effects.has_effect("sleep"):
            can_be_dodged = False

        #石化状態 回避不可
        if self.target.status_effects.has_effect("petrification"):
            can_be_dodged = False

        #技を外す 確率計算
        if prob(100 - self.move.acc):
            self.message.append(f"{self.target.name}に当たらなかった")
            return False
        
        #盲目状態 確率計算(30%で技を外す)
        if self.user.status_effects.activate_effect("blindness"):
            self.message.append(f"{self.target.name}に当たらなかった")
            return False
        
        #俊敏差による回避 確率計算
        if prob(min((self.target.stats.sp - self.user.stats.sp)/10 +self.target.stats.sp/self.user.stats.sp,90)) and can_be_dodged:
            self.message.append(f"{self.target.name}は回避した")
            return False
        
        #硬化状態 ダメージ減衰
        if self.target.status_effects.has_effect("hardening"):
            if damage > 0:
                damage = max(int(damage * 0.3), 1)

        #技命中
        self.damage(damage)
            
        return True
    
    #魔法技
    def magical_move(self):
        damage = self.calculate_damage(self.user.final_stats.mg,self.target.final_stats.md)
        #回避可能か
        can_be_dodged = True

        #眠り状態 回避不可
        if self.target.status_effects.has_effect("sleep"):
            can_be_dodged = False

        #石化状態 回避不可
        if self.target.status_effects.has_effect("petrification"):
            can_be_dodged = False

        #硬化状態 ダメージ減衰
        if self.target.status_effects.has_effect("hardening"):
            if damage > 0:
                damage = max(int(damage * 0.3), 1)

        #技命中
        self.damage(damage)
        
        return True
    
    #特殊技
    def special_move(self):
        #回避可能か
        can_be_dodged = True

        #眠り状態 回避不可
        if self.target.status_effects.has_effect("sleep"):
            can_be_dodged = False

        #石化状態 回避不可
        if self.target.status_effects.has_effect("petrification"):
            can_be_dodged = False
            
        return True
    
    #ダメージ計算
    def calculate_damage(self,at,df):
        baseDamage = at * (self.move.power / 100)				#火力指数
        diff = baseDamage * (at - df) / 3000 					#ステータス差
        low = 300 / max((at + df) - abs(at - df),1) 			#低ステータス補正
        high = pow(max((at + df) - abs(at - df),1) / 15,1.6) 	#高ステータス補正
        raito = (at + low) / (at + df + high) 					#防御に対しての攻撃の比率
        damage = baseDamage * raito + diff 						#火力指数*比率+差
        damage = damage * random.uniform(0.8,1.2)
        return int(damage)

    #ダメージ
    def damage(self,damage):
        #敵からのダメージ時は被ダメージイベント発火
        if self.target is not self.user:
            self.target.status_effects.event_trigger("on_move_damage")

        #技が命中
        if damage <= 0:
            damage_text = f"{self.target.name}はダメージを受けていない"
        else:
            damage_text = f"{self.target.name}は{damage}のダメージ"
            self.target.damage(damage)
        self.message.append(damage_text)
        
    #状態変化を付与
    def give_effects(self,effect_data):
        
        targets = []
        if effect_data.target == 's':
            targets = [self.user]
        elif effect_data.target == 'o':
            targets = [self.target]
        else:
            targets = [self.user,self.target]
        
        for _target in targets:
            #失敗 確率計算
            if prob(100 - effect_data.acc):
                if self.move.category == "special":
                    self.message.append(f"{_target.name}に変化はなかった")
                continue
            
            #生成して付与対象と発生元を登録
            _effect = effect_data.instance_effect()
            master = _target
            source = "s" if _target == self.user else "o"
            _effect.set_master_and_source(master,source)
            #バトルクラスを登録
            _effect.set_battle_class(self.battle_class)
            
            #すでに付与されている場合
            if _target.status_effects.has_effect(effect_class=effect_data.effect):
                #レベルの要素を持つ場合
                if _effect.level is not None:
                    #レベルが最大ではない時は強化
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
    
    #HP回復
    def recovey_hp(self,value,target):
        targets = []
        if target == 's':
            targets = [self.user]
        elif target == 'o':
            targets = [self.target]
        else:
            targets = [self.user,self.target]
            
        for _target in targets:
            #HP回復
            self.message.append(f"{_target.name}のHPは{value}回復した")
            _target.recover_hp(value)
    
    #ST回復
    def recovey_st(self,value,target):
        targets = []
        if target == 's':
            targets = [self.user]
        elif target == 'o':
            targets = [self.target]
        else:
            targets = [self.user,self.target]
            
        for _target in targets:
            #ST回復
            self.message.append(f"{_target.name}のSTは{value}回復した")
            _target.recover_st(value)
    