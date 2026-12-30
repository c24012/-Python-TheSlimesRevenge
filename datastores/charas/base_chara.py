import copy,random
from datastores.move_datastore import MoveDataStore as MStore
from datastores.status_effect_datastore import StatusEffectDataStore as SEStore
from datastores.treasures_datastore import TreasuresDataStore as TStore

#--キャラクラス--#
class BaseChara:
    def __init__(self):
        self.name = None			#キャラ名
        self.stats = None			#能力値
        self.final_stats = None			#計算済み能力値
        self.modifiers = None			#能力変化
        self.status_effects = None		#状態変化
        self.moves = None			#技
        self.encount_ms = ""			#エンカウントメッセージ
        self.is_dead = False			#死亡フラグ
        #モンスター用変数
        self.planned_move = None        	#次の技確率リスト

        
    #被ダメージ
    def damage(self,value,endure=False):
        self.stats.hp = max(self.stats.hp - value,0)
        if self.stats.hp == 0:
            #endure:TrueでHP1残し
            if endure:
                self.stats.hp = 1
            else:
                self.is_dead = True
                self.status_effects.event_trigger("on_dead")
    
    #体力回復
    def recover_hp(self,value):
        self.stats.hp = min(self.stats.hp + value,self.stats.max_hp)
        
    #STを消費
    def use_st(self,value):
        self.stats.st -= value
        
    #STを回復
    def recover_st(self,value):
        self.stats.st = min(self.stats.st + value,self.stats.max_st)

        
    #装備品の能力値変化を計算
    def calculate_treasures_stats(self):
        result_stats = self.treasures.get_all_stats()
        for key,value in result_stats.items():
            self.stats.set_state(key,max(self.base_stats.get_state(key) + value,1))
            
    #装備品の能力値変化値を取得
    def get_treasures_stats(self):
        return self.treasures.get_all_stats()
        
    #状態変化から能力変化を計算
    def calculate_modifier(self):
        modi_list = [0,0,0,0,0]

        #鈍感状態 能力変化無効
        if self.status_effects.has_effect("insensitive"):
            self.modifiers.set_all(modi_list)
            return

        for effect in self.status_effects.effects:
            result = effect.get_modifier()
            for i in range(5):
                modi_list[i] += result[i]
        for i in range(5):
            modi_list[i] = min(max(modi_list[i],-5),5)
        self.modifiers.set_all(modi_list)
    
    #最終能力値を計算
    def calculate_stats(self):
        stats_name = {"at","df","mg","md","sp"}
        self.final_stats = BaseStats(self.stats.max_hp,self.stats.max_st,0,0,0,0,0)
        for param in stats_name:
            final_value = max(self.stats.get_state(param) * self.modifiers.get_rate(param),1)
            self.final_stats.set_state(param,final_value)
            
    #-- ↓ 敵AI用 ↓ --#
            
    #行動AI
    def action(self,player):
        pass

    #次の技を選択
    def set_planned_move(player):
        pass
            
    #スタミナ不足技を削除
    def exclude_move_list(self,moves):
        for k in moves:
            if self.stats.st < self.moves.get_move(k).st:
                moves[k] = 0

    #次の技で確率が一番高い技を取得
    def get_planned_move(self,is_get_parsent=False):
        if self.planned_move is None:
            return
        key = max(self.planned_move,key=self.planned_move.get)
        if is_get_parsent:
            return key,int(self.planned_move[key])
        return key

    #技の選択確率をガウス分布化
    def generate_move_probabilities(self,moves,strength = 12.0):
            #重みの合計
            weight_total = sum(moves.values())
            #重みを正規化
            ratios = {k:(v / weight_total) for k,v in moves.items()}
            #ガンマ分布による乱数を生成する
            values = {k: (random.gammavariate(v * strength, 1.0) if v > 0 else 0) for k, v in ratios.items()}
            #生成後の重みの合計
            total = sum(values.values())
            #重みを正規化
            probs = {k:(v / total * 100) for k,v in values.items()}
            return probs
    
    #-- ↓ キャラクターのデータクラス ↓ --#
        
#--ステータスクラス--#
class BaseStats:
    def __init__(self,hp,st,at,df,mg,md,sp):
        self.hp = hp			#体力
        self.max_hp = hp		#最大体力
        self.st = st			#スタミナ
        self.max_st = st		#最大スタミナ(基本10固定)
        self.at = at			#攻撃
        self.df = df			#防御
        self.mg = mg			#魔法
        self.md = md			#魔防
        self.sp = sp			#俊敏
                
    #ステータス名を指定してステータス値を取得
    def get_state(self,param):
        if param not in {"hp","max_hp","st","max_st","at","df","mg","md","sp"}:
            raise ValueError(f"取得できる変数名ではありません(引数{param})")
        return getattr(self,param)
    
    #全てのステータスを取得
    def get_all_state(self):
        params = ("hp","max_hp","st","max_st","at","df","mg","md","sp")
        return {p:getattr(self,p) for p in params}
    
    #ステータス名を指定してステータス値を設定
    def set_state(self,param,value):
        if param not in {"hp","max_hp","st","max_st","at","df","mg","md","sp"}:
            raise ValueError("変更できる変数名ではありません(引数{param})")
        setattr(self,param,value)
        
#--能力変化クラス--#
class BaseModifiers:
    def __init__(self):
        self.rate = {		
            -5:1/5 , -4:1/3 , -3:1/2 , -2:2/3 , -1:3/4 , 0:1 , 1:1.25 , 2:1.5 , 3:2 , 4:2.5 , 5:3
            }				#変化倍率定義
        self.at = 0			#攻撃
        self.df = 0			#防御
        self.mg = 0			#魔法
        self.md = 0			#魔防
        self.sp = 0			#俊敏
        
    #一括登録
    def set_all(self,modi_list):
        self.at,self.df,self.mg,self.md,self.sp = modi_list
        
    #ステータス名を指定して倍率を取得
    def get_rate(self,param):
        return self.rate[self.get_modi(param)]
                
    #ステータス名を指定して変化値を取得
    def get_modi(self,param):
        return getattr(self,param)
        
#--状態変化クラス--#
class BaseStatusEffects:
    def __init__(self):
        self.effects = []
        
    #状態変化を付与
    def add_effect(self,effect):
        self.effects.append(effect)

    #状態変化を解除
    def remove_effect(self,effect):
        self.effects.remove(effect)
        
    #特定の状態のレベルを上昇
    def level_up(self,effect_class,lv=1):
        for i in range(len(self.effects)):
            if isinstance(self.effects[i],effect_class):
                self.effects[i].level += lv
                self.effects[i].level = min(self.effects[i].level,3)
        
    #特定の状態を持っているかを取得
    def has_effect(self,effect_tag=None,effect_class=None,effect_name=None):
        if effect_class is not None:
            return any(isinstance(effect,effect_class) for effect in self.effects)
        elif effect_name is not None:
            return any(effect_name == effect.name for effect in self.effects)
        elif effect_tag is not None:
            _class = SEStore().get_class(effect_tag)
            return any(isinstance(effect,_class) for effect in self.effects)
        
    #所持している状態を取得
    def get_effect(self,effect_tag=None,effect_class=None,effect_name=None):
        if effect_class is not None:
            return next((effect for effect in self.effects if isinstance(effect,effect_class)),None)
        elif effect_name is not None:
            return next((effect for effect in self.effects if effect_name == effect.name),None)
        elif effect_tag is not None:
            _class = SEStore().get_class(effect_tag)
            return next((effect for effect in self.effects if isinstance(effect,_class)),None)
        
    #状態のターン経過
    def turn_check(self,source):
        #解除する状態リスト
        remove_effects = []
        #所持している状態のターンを1減少
        for i in range(len(self.effects)):
            #発生元が異なる場合は無視
            if self.effects[i].source != source:
                continue
            #残りターンを減らす
            self.effects[i].reduce_turn()
            turns_left = self.effects[i].get_turn()
            #残りターンが0の場合、状態を解除
            if turns_left is not None and turns_left <= 0:
                remove_effects.append(self.effects[i])
        for effect in remove_effects:
            self.effects.remove(effect)
        return remove_effects

    #状態リストを初期化
    def reset(self):
        self.effects.clear()

    #各状態に戦闘クラスを登録
    def set_battle_class(self,battle_class):
        for effect in self.effects:
            effect.set_battle_class(battle_class)

    #効果発動
    def activate_effect(self,effect_tag,*args):
        effect = self.get_effect(effect_tag=effect_tag)
        #指定された状態を持っていない場合は返却
        if effect is None:
            return False
        #状態の効果発動
        result = effect.process_effect(*args)
        if result is None:
            return False
        else:
            return result
            
    #--イベント起動--#
    def event_trigger(self,event):
        for effect in self.effects:
            #event名の関数を取得して呼び出し
            func = getattr(effect,event,None)
            if func is not None:
                func()
    
#--技クラス--#
class BaseMoves:
    def __init__(self,move_tags):
        store = MStore()
        moves = []
        for tag in move_tags:
            move = store.inst(tag)
            if move is not None:
                moves.append(move)
        self.moves = moves
        self.before_move = None
        
    def get_move(self,move_name):
        for move in self.moves:
            if move.name == move_name:
                return move
        return None

    def has_move(self,tag=None,move=None,name=None):
        move_class = None
        if tag is not None:
            move_class = MStore().get_class(tag)
        elif move is not None:
            move_class = type(move)
        elif name is not None:
            _move = next((x for x in self.moves if x.name == name),None)
            return _move is not None
        _move = next((x for x in self.moves if isinstance(x,move_class)),None)
        return _move is not None
    
    def add_move(self,move):
        self.moves.append(move)

    def remove_move(self,move):
        _move = next((x for x in self.moves if isinstance(x,type(move))),None)
        if _move is None:
            raise ValueError(f"技:{move.name} は技リストに存在しません")
        self.moves.remove(_move)

    def get_len(self):
        return len(self.moves)

    def set_before_move(self,move):
        self.before_move = move

    def reset_before_move(self):
        self.before_move = None

#--お宝クラス--#
class BaseTreasures:
    def __init__(self,treasures):
        self.treasures = []
        for tag in treasures:
            self.treasures.append(TStore().inst(tag))
        
    def add_treasure(self,treasure):
        self.treasures.append(treasure)
        
    def remove_treasure(self,treasure):
        _treasure = next((x for x in self.treasures if isinstance(x,type(treasure))),None)
        if _treasure is None:
            raise ValueError(f"お宝:{_treasure.name} はお宝リストに存在しません")
        self.treasures.remove(_treasure)

    def has_treasure(self,tag=None,treasure_class=None,name=None):
        if tag is not None:
            _class = TStore().get_class(tag)
            return any(isinstance(_treasure,_class) for _treasure in self.treasures)
        elif treasure_class is not None:
            return any(isinstance(_treasure,treasure_class) for _treasure in self.treasures)
        elif name is not None:
            return any(_treasure.name == name for _treasure in self.treasures)

    def get_treasure(self,tag=None,treasure_class=None,name=None):
        if tag is not None:
            _class = TStore().get_class(tag)
            return next((isinstance(_treasure,_class) for _treasure in self.treasures),None)
        elif treasure_class is not None:
            return next((isinstance(_treasure,treasure_class) for _treasure in self.treasures),None)
        elif name is not None:
            return next((_treasure.name == name for _treasure in self.treasures),None)

        
    def get_len(self):
        return len(self.treasures)

    def get_all_stats(self):
        params = ["max_hp","max_st","at","df","mg","md","sp"]
        values = [0,0,0,0,0,0,0]
        for trs in self.treasures:
            if trs.stats is None:
                continue
            _stats = trs.stats.get_all()
            for i in range(len(values)):
                values[i] += _stats[i]
        result = dict(zip(params,values))
        return result

    def set_battle_class(self,battle_class):
        for i in range(self.get_len()):
            self.treasures[i].set_battle_class(battle_class)

    #効果発動
    def activate_effect(self,treasure_tag):
        treasure = self.get_treasure(treasure_tag=treasure_tag)
        #指定された状態を持っていない場合は返却
        if treasure is None:
            return False
        #状態の効果発動
        result = treasure.process_effect()
        if result is None:
            return False
        else:
            return result

    #--イベント起動--#
    def event_trigger(self,event):
        for effect in self.treasures:
            #event名の関数を取得して呼び出し
            func = getattr(effect,event,None)
            if func is not None:
                func()