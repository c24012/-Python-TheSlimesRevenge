from common import enter,prob
from .battle_ui import BattleUI
from .move_processor import MoveProcessor
from .status_effect_processor import StatusEffectProcessor

class Battle:
    def __init__(self,player,enemy,encount_text=None):
        self.ui = BattleUI(player,enemy)
        self.mp = MoveProcessor(player,enemy,self.ui,self)
        self.sep = StatusEffectProcessor(player,enemy,self.ui,self)
        self.player = player
        self.enemy = enemy
        self.encount_text = encount_text
        self.battle_turn = [0]
        self.is_dead = None
        self.start()
    
    def get_result(self):
        return self.is_dead
    
    def start(self):
        #遭遇
        self.encount(self.encount_text)

        #所持中のお宝にバトルクラスを登録
        self.player.treasures.set_battle_class(self)
        #所持中の状態にバトルクラスを登録
        self.player.status_effects.set_battle_class(self)
        self.enemy.status_effects.set_battle_class(self)
        #お宝の戦闘開始イベント発火
        self.player.treasures.event_trigger("on_start_battle")
        self.sep.view_ui()
        
        #戦闘ターン数初期化
        self.battle_turn[0] = 0
        
        while True:
            #戦闘ターンカウント
            self.battle_turn[0] += 1
            
            #敵の技選択確率を前もって決めておく
            self.enemy.set_planned_move(self.player,self.battle_turn[0])
            
            #状態チェック
            self.status_effects_check()
            
            #プレイヤーの行動
            self.player_turn()
            
            #死亡確認
            if self.is_dead_check() is not None:
                self.finish_battle()
                return
            
            #敵の行動
            self.enemy_turn()
            
            #死亡確認
            if self.is_dead_check() is not None:
                self.finish_battle()
                return
            
            #状態チェック
            self.status_effects_check()
            
            #お互いのSTを回復する
            self.player.recover_st(1)
            self.enemy.recover_st(1)
        
    #--遭遇--#
    def encount(self, text):
        #UI表示
        enter(self.ui.encount,args=[text])
        
    #--プレイヤーの行動--#
    def player_turn(self):
        #プレイヤーターン開始ui
        enter(self.ui.turn_start,args=[True,self.battle_turn[0]])
        #状態変化の残りターン消費(発生元:プレイヤー)
        remove_se = self.player.status_effects.turn_check(source="s")
        if len(remove_se) > 0:
            messages = []
            for i in range(0,len(remove_se),3):
                for effect in remove_se[i:i+3]:
                    messages.append(f"{self.player.name}の{effect.name}の効果が消えた")
                enter(self.ui.free,args=[messages])
        #行動開始イベント発火&UI表示
        self.player.status_effects.event_trigger("on_action_start")
        self.sep.view_ui()
        #お宝による能力値増減の更新
        self.player.calculate_treasures_stats()
        #状態変化による能力変化の更新
        self.player.calculate_modifier()

        #行動
        is_dead = self.turn_action(is_player=True)
        if is_dead:
            return

        #行動終了イベント発火
        self.player.status_effects.event_trigger("on_action_end")
        self.sep.view_ui()
        #状態変化の残りターン消費(発生元:敵)
        remove_se = self.player.status_effects.turn_check(source="o")
        if len(remove_se) > 0:
            messages = []
            for i in range(0,len(remove_se),3):
                for effect in remove_se[i:i+3]:
                    messages.append(f"{self.player.name}の{effect.name}の効果が消えた")
                enter(self.ui.free,args=[messages])
        #お宝による能力値増減の更新
        self.player.calculate_treasures_stats()
        #状態変化による能力変化の更新
        self.player.calculate_modifier()
        
    #--敵の行動--#
    def enemy_turn(self):
        #敵ターン開始ui
        enter(self.ui.turn_start,args=[False,self.battle_turn[0]])
        #行動開始イベント発火
        self.enemy.status_effects.event_trigger("on_action_start")
        self.sep.view_ui()
        #状態変化による能力変化の更新
        self.enemy.calculate_modifier()
        #状態変化の残りターン消費(発生元:敵)
        remove_se = self.enemy.status_effects.turn_check(source="s")
        if len(remove_se) > 0:
            messages = []
            for i in range(0,len(remove_se),3):
                for effect in remove_se[i:i+3]:
                    messages.append(f"{self.enemy.name}の{effect.name}の効果が消えた")
                enter(self.ui.free,args=[messages])
        #行動
        is_dead = self.turn_action(is_player=False)
        if is_dead:
            return

        #行動終了イベント発火
        self.enemy.status_effects.event_trigger("on_action_end")
        self.sep.view_ui()
        #状態変化の残りターン消費(発生元:プレイヤー)
        remove_se = self.enemy.status_effects.turn_check(source="o")
        if len(remove_se) > 0:
            messages = []
            for i in range(0,len(remove_se),3):
                for effect in remove_se[i:i+3]:
                    messages.append(f"{self.enemy.name}の{effect.name}の効果が消えた")
                enter(self.ui.free,args=[messages])
        #状態変化による能力変化の更新
        self.enemy.calculate_modifier()

    #それぞれのターン内行動
    def turn_action(self,is_player):
        _chara = self.player if is_player else self.enemy
        turn = 1
        while turn > 0:
            #ねむり状態
            if _chara.status_effects.has_effect("sleep"):
                enter(self.ui.free,args=[[f"{_chara.name}はぐっすり眠っている.."]])
                break
            #石化状態
            if _chara.status_effects.has_effect("petrification"):
                enter(self.ui.free,args=[[f"{_chara.name}は石化して動けない！"]])
                break

            if is_player:
                self.select_action()
            else:
                #技を選択(行動AI)
                move = self.enemy.action(self.player)
                #発動する技分のスタミナを消費
                self.enemy.use_st(move.st)
                #選択した技を発動
                self.mp.use_a_move(move,is_player=False)
            turn -= 1

            #死亡確認
            if self.is_dead_check() is not None:
                return True

            #連撃発動
            if _chara.status_effects.activate_effect("consecutive_attacks"):
                enter(self.ui.free,args=[[f"{_chara.name}の連撃の効果が発動した！"]])
                turn += 1
    
    #--状態チェック--#
    def status_effects_check(self):
        #状態変化による能力変化の更新
        self.player.calculate_modifier()
        self.enemy.calculate_modifier()
    
    #--死亡チェック--#
    def is_dead_check(self):
        if self.player.is_dead:
            return True
        elif self.enemy.is_dead:
            return False
        else:
            return None
        
    #--敵の技を習得--#
    def learn_move(self):
        #相手の模倣できる技を取得
        moves = []
        for move in self.enemy.moves.moves:
            #模倣できない技を除外
            if move.enemy_only:
                continue
            #プレイヤーがすでに覚えている技も除外
            elif self.player.moves.get_move(move.name) is not None:
                continue
            else:
                moves.append(move)
        #模倣できる技がない場合
        if not moves:
            enter(self.ui.free,args=[[f"{self.player.name}が模倣できる技がなかった..."]])
            return
                
        #選択肢UI
        result = enter(self.ui.learn_move,max_num=len(moves),args=[moves],is_info=True)
        
        if isinstance(result,str):
            # *n: 詳細へ
            if result[0] == '*':
                self.move_info(move=moves[int(result[1])-1],is_learn_move=True)
        # 数値
        else:
            # 1∼N:各技を習得
            if 1 <= result <= 9 and isinstance(result,int):
                self.player.moves.add_move(moves[result-1])
                enter(self.ui.free,args=[[f"{self.player.name}は{moves[result-1].name}をおぼえた！"]])

    #--戦闘終了後処理--#
    def finish_battle(self):
        #プレイヤーの状態変化を初期化
        self.player.status_effects.reset()
        self.is_dead = self.is_dead_check()
        if self.is_dead:
            enter(self.ui.battle_end,args=[f"{self.player.name}は死んでしまった.."])
        else:
            enter(self.ui.battle_end,args=[f"{self.enemy.name}を倒した！"])
            #技の習得へ
            self.learn_move()

        

        
    #-- ↓ プレイヤーのコマンド選択 ↓ --#
        
    #--行動選択--#
    def select_action(self):
        #UI表示
        result = enter(self.ui.select_action,max_num=4)
        
        # <1:戦う> 技選択へ
        if result == 1:
            self.move_list(page=0)
        # <2:状態変化> 状態変化確認へ
        elif result == 2:
            self.select_check_status_effect()
        # <3:能力確認> ステータス確認へ
        elif result == 3:
            self.check_stats()
        # <4:お宝確認> お宝確認へ
        elif result == 4:
            self.treasure_list(page=0)
            
    #--攻撃技選択--# 
    def move_list(self,page):
        
        #このページの技の数
        move_count = len(self.player.moves.moves) - (page * 9)
        #最大ページ数
        max_page = (len(self.player.moves.moves) - 1) // 9
        #次のページがあるか確認
        last_page = (page == max_page)
        #前のページがあるか確認
        first_page = (page == 0)
        
        #UI表示
        result = enter(self.ui.move_list,max_num=move_count,args=[page],
                       is_info=True,is_back=True,is_next=True,is_before=True)
        
        if isinstance(result,str):
            # "":次のページへ
            if result == "":
                self.move_list(0 if last_page else page + 1)
            # b: 前のページへ
            elif result == "b":
                self.move_list(max_page if first_page else page - 1)
            # *n: 詳細へ
            elif result[0] == '*':
                self.move_info(page=page,num=int(result[1]))
        # 数値
        else:
            # 1∼9:各技を繰り出す
            if 1 <= result <= 9 and isinstance(result,int):
                move = self.player.moves.moves[page*9 + result - 1]
                #STが足りていたら発動
                if move.st <= self.player.stats.st:
                    self.player.use_st(move.st)
                    self.mp.use_a_move(move,is_player=True)
                else:
                    enter(self.ui.free,args=[["STが足りない！"]])
                    self.move_list(page)
            # 0:行動選択へ
            elif result == 0:
                self.select_action()
                
    #--攻撃技詳細--#
    def move_info(self,page=0,num=0,move=None,is_learn_move=False):
        #技データを取得
        if is_learn_move:
            _move = move
        else:
            _move = self.player.moves.moves[page*9 + num - 1]
        #付与する状態の数を取得
        effect_cocunt = 0 if _move.effects is None else len(_move.effects)
        
        #UI表示
        result = enter(self.ui.move_info, max_num=effect_cocunt, args=[_move] ,is_next=True)
        # 数値
        if isinstance(result,int) and result != 0:
            # 1∼2:付与する状態の詳細確認へ
            if 1 <= result <= 2:
                effect = _move.effects[result-1]
                self.status_effect_info_from_move(effect,page,num,move,is_learn_move)
        else:
            #技習得時なら習得画面にもどる
            if is_learn_move:
                self.learn_move()
            else:
                #技一覧にもどる
                self.move_list(page)
                
    #--技の付与状態詳細--#
    def status_effect_info_from_move(self,effect,page,num,move=None,is_learn_move=False):
        _effect = effect.instance_effect()
        #付与する状態の数を取得
        effect_cocunt = 0 if _effect.effects is None else len(_effect.effects)

        #UI表示
        result = enter(self.ui.status_effect_info_from_move,max_num=effect_cocunt,args=[effect])
        # 数値
        if isinstance(result,int):
            # 1∼2:付与する状態の詳細確認へ
            if 1 <= result <= 2:
                self.status_effect_info_from_move(_effect.effects[result-1],page,num,move,is_learn_move)
            else:
                #技詳細にもどる
                self.move_info(page,num,move,is_learn_move)
        else:
            #技詳細にもどる
            self.move_info(page,num,move,is_learn_move)
        
    #--誰の状態変化を確認するか選択--#
    def select_check_status_effect(self):
        #UI表示
        result = enter(self.ui.select_check_status_effect,max_num=2,is_back=True)
        
        # <1:自分の状態変化を確認> 状態変化の確認へ(プレイヤー)
        if result == 1:
            self.check_status_effect(page=0,is_player=True)
        # <1:相手の状態変化を確認> 状態変化の確認へ(敵)
        elif result == 2:
            self.check_status_effect(page=0,is_player=False)
        elif result == 0:
            #行動選択に戻る
            self.select_action()
        
    #--状態変化の確認--#
    def check_status_effect(self,page,is_player):
        if is_player:
            #{page}ページの状態変化の数
            effect_count = len(self.player.status_effects.effects) - (page * 5)
            #最大ページ数
            max_page = (len(self.player.status_effects.effects) - 1) // 5
        else:
            #{page}ページの状態変化の数
            effect_count = len(self.enemy.status_effects.effects) - (page * 5)
            #最大ページ数
            max_page = (len(self.enemy.status_effects.effects) - 1) // 5
        #次のページがあるか確認
        last_page = (page == max_page)
        #前のページがあるか確認
        first_page = (page == 0)

        #UI表示
        result = enter(self.ui.check_status_effect,max_num=effect_count,args=[page,is_player],
                       is_back=True,is_next=True,is_before=True)
        
        if isinstance(result,str):
            # "":次のページへ
            if result == "":
                self.check_status_effect(0 if last_page else page + 1,is_player)
            # b: 前のページへ
            elif result == "b":
                self.check_status_effect(max_page if first_page else page - 1,is_player)
        # 数値
        else:
            # 0 or None:行動選択へ
            if result == 0 or result is None:
                self.select_action()
            # 1-9:詳細
            elif 1 <= result and result <= 9:
                self.status_effect_info(page,is_player,result)
            
    
    #--状態詳細--#
    def status_effect_info(self,page,is_player,num):
        if is_player:
            _effect = self.player.status_effects.effects[page*5 + num - 1]
        else:
            _effect = self.enemy.status_effects.effects[page*5 + num - 1]

        #付与する状態の数を取得
        effect_cocunt = 0 if _effect.effects is None else len(_effect.effects)

        #UI表示
        result = enter(self.ui.status_effect_info,max_num=effect_cocunt,args=[page,is_player,num],is_next=True)
        # 数値
        if isinstance(result,int):
            # 1∼2:付与する状態の詳細確認へ
            if 1 <= result <= 2:
                self.status_effect_info_from_status_effect(_effect.effects[result-1],page,is_player,num)
            else:
                #技一覧にもどる
                self.check_status_effect(page,is_player)
        else:
            #技一覧にもどる
            self.check_status_effect(page,is_player)

                    
    #--状態変化の付与状態詳細--#
    def status_effect_info_from_status_effect(self,effect,page,is_player,num):
        _effect = effect.instance_effect()
        #付与する状態の数を取得
        effect_cocunt = 0 if _effect.effects is None else len(_effect.effects)

        #UI表示
        result = enter(self.ui.status_effect_info_from_treasure,max_num=effect_cocunt,args=[effect],is_next=True)
        # 数値
        if isinstance(result,int):
            # 1∼2:付与する状態の詳細確認へ
            if 1 <= result <= 2:
                self.status_effect_info_from_status_effect(_effect.effects[result-1],page,is_player,num)
            else:
                #状態詳細にもどる
                self.status_effect_info(page,is_player,num)
        else:
            #状態詳細にもどる
            self.status_effect_info(page,is_player,num)
    
    #--ステータス確認--#
    def check_stats(self):
        #UI表示
        enter(self.ui.check_stats)
        #行動選択に戻る
        self.select_action()
        
    #--お宝確認--# 
    def treasure_list(self,page):
        
        #このページの技の数
        move_count = len(self.player.treasures.treasures) - (page * 9)
        #最大ページ数
        max_page = (len(self.player.treasures.treasures) - 1) // 9
        #次のページがあるか確認
        last_page = (page == max_page)
        #前のページがあるか確認
        first_page = (page == 0)
        
        #UI表示
        result = enter(self.ui.treasures_list,max_num=move_count,args=[page],
                       is_info=True,is_back=True,is_next=True,is_before=True)
        
        if isinstance(result,str):
            # "":次のページへ
            if result == "":
                self.treasure_list(0 if last_page else page + 1)
            # b: 前のページへ
            elif result == "b":
                self.treasure_list(max_page if first_page else page - 1)
        # 数値
        else:
            # 1∼9:各技を繰り出す
            if 1 <= result <= 9 and isinstance(result,int):
                self.treasure_info(page,result)
            # 0:行動選択へ
            elif result == 0:
                self.select_action()
                
    #--お宝詳細--#
    def treasure_info(self,page,num):
        #お宝データを取得
        treasure = self.player.treasures.treasures[page*9 + num - 1]
        #付与する状態の数を取得
        effect_cocunt = 0 if treasure.effects is None else len(treasure.effects)
        
        #UI表示
        result = enter(self.ui.treasure_info, max_num=effect_cocunt, args=[treasure] ,is_next=True)
        # 数値
        if isinstance(result,int):
            # 1∼2:付与する状態の詳細確認へ
            if 1 <= result <= 2:
                effect = treasure.effects[result-1]
                self.status_effect_info_from_treasure(effect,page,num)
            else:
                #お宝確認にもどる
                self.treasure_list(page)
        else:
            #お宝確認にもどる
            self.treasure_list(page)
                    
    #--お宝の付与状態詳細--#
    def status_effect_info_from_treasure(self,effect,page,num):
        _effect = effect.instance_effect()
        #付与する状態の数を取得
        effect_cocunt = 0 if _effect.effects is None else len(_effect.effects)

        #UI表示
        result = enter(self.ui.status_effect_info_from_treasure,max_num=effect_cocunt,args=[effect],is_next=True)
        # 数値
        if isinstance(result,int):
            # 1∼2:付与する状態の詳細確認へ
            if 1 <= result <= 2:
                self.status_effect_info_from_treasure(_effect.effects[result-1],page,num)
            else:
                #お宝詳細にもどる
                self.treasure_info(page,num)
        else:
            #お宝詳細にもどる
            self.treasure_info(page,num)

        
        
        
        
