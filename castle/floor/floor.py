from common import enter,load_json,pickup,random
from datastores.chara_datastore import CharaDataStore as CStore
from castle.battle.battle import Battle
from castle.treasure_hunt.treasure_hunt import TreasureHunt
from castle.events.events import Events
from .floor_ui import FloorUI

class Floor:
    def __init__(self,player):
        self.player = player
        self.floor = [1]
        self.rooms = None
        self.ui = FloorUI(player,self.floor)
        self.enemy = None
        self.is_defeated_king = None
        self.start()
        
    def start(self):
       #導入
       enter(self.ui.enter_floor)
       #部屋を生成
       self.create_room()
       #行動選択へ
       self.select_action()

    def get_result(self):
        return self.is_defeated_king
       
    #次のフロアへ
    def next_floor(self):
        self.floor[0] += 1
        if self.floor[0] == 11:
            self.exit_castle(is_defeated_king=True)
        else:
            self.start()
        
    #魔王城から脱出
    def exit_castle(self,is_defeated_king):
        self.is_defeated_king = is_defeated_king

	#部屋を作成
    def create_room(self):
        rooms = []
        #戦闘部屋
        enemys_tag = load_json(f"loot_tables/floors/floor_{self.floor[0]}.json")["enemys"]
        for tag in enemys_tag:
            rooms.append([tag,False])
        #お宝
        rooms.append(["treasure",False])
        rooms.append(["treasure",False])
        #イベント
        rooms.append(["event",False])
        rooms.append(["event",False])
        #休憩
        rooms.append(["rest",False,False])
        rooms.append(["rest",False,False])
        #階段
        rooms.append(["next",False])
        random.shuffle(rooms)
        self.rooms = rooms
        
        
    #-- ↓ プレイヤーのコマンド選択 ↓ --#
        
    #--行動選択--#
    def select_action(self):

        #古びた図鑑を所持時,敵の名前を表示
        #enemy_name = self.enemy.name if self.player.treasures.has_treasure(tag="old_encyclopedia") else None

        #UI表示
        result = enter(self.ui.select_action,max_num=4,is_back=True)
        
        # <0:リタイア> リタイア確認へ
        if result == 0 or result is None:
            self.retire()
        # <1:探索> 部屋選択へ
        elif result == 1:
            self.select_room()
        # <2:技確認> 技確認へ
        elif result == 2:
            self.move_list(0)
        # <3:能力確認> 能力確認へ
        elif result == 3:
            self.check_stats()
        # <4:お宝確認> お宝確認へ
        elif result == 4:
            self.treasure_list(0)

	#--部屋選択--#
    def select_room(self):
        #UI表示
        result = enter(self.ui.select_room,max_num=9,args=[self.rooms],is_back=True)
        
        # <0:もどる> 行動選択へ
        if result == 0:
            self.select_action()
        # <1~9> 各部屋の処理
        if 1 <= result <= 9:
            #探索最終確認
            yes_or_no = enter(self.ui.is_enter_room,args=[result],is_next=True,is_back=True,is_closed=True)
            if yes_or_no == 0 or yes_or_no == "n":
                self.select_room()
                return
            
            if len(self.rooms[result-1]) == 2:
                if self.rooms[result-1][0] == "next":
                    is_empty = False
                else:
                    is_empty = self.rooms[result-1][1]
            else:
                is_empty = self.rooms[result-1][2]

            if is_empty:
                self.invalid_room(result)
                return

            #導入UI
            enter(self.ui.enter_room,args=[result])
            room = self.rooms[result-1][0]
            self.rooms[result-1][1] = True
            #お宝
            if room == "treasure":
                self.treasure_hunt()
            #イベント
            elif room == "event":
                self.events()
            #休憩
            elif room == "rest":
                self.rest_area(result)
            #階段
            elif room == "next":
                self.stairs()
            #戦闘
            else:
                self.enemy = CStore().inst(room)
                self.battle()

    #--無効部屋--#
    def invalid_room(self,room_num):
        enter(self.ui.empty_room,args=[room_num])
        self.select_room()

    #--リタイア--#
    def retire(self):
        result = enter(self.ui.retire,is_closed=True)
        if result == "y":
            pass
        else:
            self.select_action()
        
    #--モンスターとの戦闘--#
    def battle(self):
        is_dead = Battle(self.player,self.enemy).get_result()
        if is_dead:
            self.exit_castle(is_defeated_king=False)
        else:
            self.select_room()

    #--お宝採集--#
    def treasure_hunt(self):
        TreasureHunt(self.player,self.floor[0])
        self.select_room()

    #--イベント--#
    def events(self):
        is_dead = Events(self.player,self.floor[0]).get_result()
        if is_dead:
            self.exit_castle(is_defeated_king=False)
        else:
            self.select_room()
            
    #--休憩部屋--#
    def rest_area(self,room_num):
        #休憩部屋の使用確認UI
        yes_or_no = enter(self.ui.is_rest,is_closed=True)
        if yes_or_no == "n":
            self.select_room()
            return

        self.rooms[room_num-1][2] = True
        
        #通常の回復量(HP:30%,ST:100%)
        hp_amount = 30
        st_amount = 100

        #闇討ちの呪玉
        if self.player.treasures.has_treasure("ambush_orb"):
            hp_amount = max(hp_amount - 5,0)

        #休憩してHPとTPを回復
        hp_value = int(self.player.stats.max_hp * (hp_amount / 100))
        st_value = int(self.player.stats.max_st * (st_amount / 100))
        self.player.recover_hp(hp_value)
        self.player.recover_st(st_value)
        #UI表示
        enter(self.ui.rest_area,args=[hp_value,st_value])
        #行動選択へ
        self.select_room()

	#--階段--#
    def stairs(self):
        yes_or_no = enter(self.ui.stairs,is_closed=True)
        if yes_or_no == "y":
            enter(self.ui.next_floor)
            self.next_floor()
        else:
            self.select_room()
            
    
    #-- ↓ 情報確認用コマンド ↓ --#
    
    #--技の確認--# 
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
                       is_back=True,is_next=True,is_before=True)
        
        if isinstance(result,str):
            # "":次のページへ
            if result == "":
                self.move_list(0 if last_page else page + 1)
            # b: 前のページへ
            elif result == "b":
                self.move_list(max_page if first_page else page - 1)
        # 数値
        else:
            # 1∼9:技の詳細へ
            if 1 <= result <= 9 and isinstance(result,int):
                self.move_info(page=page,num=result)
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
    
    #--ステータス確認--#
    def check_stats(self):
        #UI表示
        enter(self.ui.check_stats)
        #行動選択に戻る
        self.select_action()
        
    #--お宝確認--# 
    def treasure_list(self,page):
        print("確認")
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
        print("詳細")
        #技データを取得
        treasure = self.player.treasures.treasures[page*9 + num - 1]
        #付与する状態の数を取得
        effect_cocunt = 0 if treasure.effects is None else len(treasure.effects)
        
        #UI表示
        result = enter(self.ui.treasure_info, max_num=effect_cocunt, args=[treasure] ,is_next=True)
        # 数値
        if isinstance(result,int) and result != 0:
            # 1∼2:付与する状態の詳細確認へ
            if 1 <= result <= 2:
                effect = treasure.effects[result-1]
                self.status_effect_info_from_treasure(effect,page,num)
        else:
            #お宝確認にもどる
            self.treasure_list(page)
                    
    #--お宝の付与状態詳細--#
    def status_effect_info_from_treasure(self,effect,page,num):
        _effect = effect.instance_effect()
        #付与する状態の数を取得
        effect_cocunt = 0 if _effect.effects is None else len(_effect.effects)

        #UI表示
        result = enter(self.ui.status_effect_info_from_treasure,max_num=effect_cocunt,args=[effect])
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
    

        
        
        
        
        
        
        