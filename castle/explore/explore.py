from common import prob,pickup,load_json,enter,text_width,split_text
from datastores.treasures_datastore import TreasuresDataStore as TStore
from datastores.chara_datastore import CharaDataStore as CStore
from datastores.status_effect_datastore import StatusEffectDataStore as SEStore
from datastores.move_datastore import MoveDataStore as MStore
from castle.battle.battle import Battle
from .explore_ui import ExploreUI

class Explore:
    def __init__(self,player,floor):
        self.player = player
        self.floor = floor
        self.ui_texts = [""] * 16
        self.i = 0
        self.data = self.choices_event()
        self.ui = ExploreUI(player,floor)
        self.is_dead = False
        self.is_cancel = False
        self.start()

    def get_result(self):
        return self.is_dead

    #--イベントの抽選--#
    def choices_event(self):
        event_tags = load_json(f"loot_tables/floors/floor_{self.floor}.json")["events"]
        event_tag = pickup(event_tags)
        event_data = load_json(f"events/{event_tag}.json")
        return event_data

    #--探索開始--#
    def start(self):
        #導入UI
        enter(self.ui.start_explore)
        #フレームテキストにイベント名を登録
        self.ui.set_frame_text(self.data["name"])
        #メインイベント起動
        self.event("main_event")

    #--イベント処理--#
    def event(self,event_tag):
         #--イベントの種類ごとに繰り返し処理--#
        for type,contents in self.data[event_tag].items():
            #プレイヤーが死んだ場合ループを抜ける
            if self.is_dead:
                return
            #キャンセルが入った場合はループを抜ける
            if self.is_cancel:
                break
            #text:テキスト表示
            if "text" in type:
                self.texts(contents)
            #choices:選択肢
            elif "choices" in type:
                self.choices(contents)
                return
            #get_treasure:お宝入手
            elif "get_treasure" in type:
                self.get_treasure(contents)
            #miss_treasure:お宝を削除
            elif "remove_treasure" in type:
                self.remove_treasure(contents)
            #add_move:技を覚える
            elif "get_move" in type:
                self.get_move(contents)
            #forget_move:技を削除
            elif "remove_move" in type:
                self.remove_move(contents)
            #battle:戦闘
            elif "battle" in type:
                self.battle(contents)
            #recover:回復
            elif "recover" in type:
                self.recover(contents)
            #damage:ダメージ
            elif "damage" in type:
                self.damage(contents)
        #キャンセル
        if self.is_cancel:
            self.next_page()
            self.texts(self.data["cancel"]["text"])

    #--文章表示--#
    def texts(self,contents):
        #1行の最大表示文字数46(全角23)文字
        for text in contents:
            if text_width(text) > 46:
                #46文字ごとに改行を挿入
                lines = split_text(text, 46,indent=2)
                for line in lines:
                    self.ui_texts[self.i] = line
                    self.i += 1
            else:
                self.ui_texts[self.i] = text
                self.i += 1
            #1文ごとに改行を挿入
            self.i += 1
            #UI表示
            enter(self.ui.texts,args=[self.ui_texts[0:6]])
            #表示行数が6行を超えた場合は、次のページに進む
            if self.i >= 6:
                self.next_page()

    #--選択肢表示--#
    def choices(self,contents):
        #ページ送り
        self.next_page()
        choice_texts = []
        for type,content in contents.items():
            if type == "message":
                message = content
            elif "choice" in type:
                choice_texts.append(content["text"])
        #UI表示
        result = enter(self.ui.choices,args=[message, choice_texts],max_num=len(choice_texts))
        #選択肢に応じたイベントを起動
        self.event(contents[f"choice{result}"]["next_event"])

    #--お宝取得--#
    def get_treasure(self,contents):
        #抽選
        if prob(100-contents["prob"]):
            #お宝が見つからなかった場合の表示
            if "miss_text" in contents:
                self.texts([contents["miss_text"]])
            return
        #お宝を生成
        treasure = TStore().inst(contents["tag"])

        #お宝を入手
        self.player.treasures.add_treasure(treasure)
        #UI表示
        self.texts([f"{self.player.name}は{treasure.name}を手に入れた！"])

    #--お宝を削除--#
    def remove_treasure(self,contents):
        #お宝が一つもない場合はメッセージ表示して終了
        if self.player.treasures.get_len() == 0:
            #キャンセルフラグON
            self.cancel = True
            #UI表示
            self.texts([f"{self.player.name}はお宝を持っていなかった"])
            return

        remove_treasure = None
        #リストから選択して削除
        if contents["type"] == "select":
            #ページ送り
            self.next_page()
            #削除するお宝を選択
            remove_treasure = self.select_treasure()
        elif contents["type"] == "random":
            remove_treasure = pickup(self.player.treasures.treasures)
        #技を忘れる
        self.player.treasures.remove_treasure(remove_treasure)
        #UI表示
        self.texts([f"{self.player.name}は{remove_treasure.name}を失った！"])
        self.i += 1

    #--技を覚える--#
    def get_move(self,contents):
        #すでに技を覚えている場合
        if self.player.moves.has_move(contents["tag"]):
            #UI表示
            self.texts([f"すでに{self.player.name}は{MStore().inst(contents["tag"]).name}を覚えていた"])
            return

        #抽選
        if prob(100 - contents["prob"]):
            #技を覚えられなかった場合の表示
            self.texts([contents["miss_text"]])
            return
        
        #技を生成
        move = MStore().inst(contents["tag"])
        
        #技を覚える
        self.player.moves.add_move(move)
        #UI表示
        self.texts([f"{self.player.name}は{move.name}を覚えた！"])
        self.i += 1

    #--技を削除--#
    def remove_move(self,contents):
        #お宝が一つもない場合はメッセージ表示して終了
        if self.player.moves.get_len() <= 1:
            #キャンセルフラグON
            self.cancel = True
            #UI表示
            self.texts([f"{self.player.name}は覚えている技が1つしかなかった"])
            return

        remove_move = None
        #リストから選択して削除
        if contents["type"] == "select":
            #ページ送り
            self.next_page()
            #忘れる技を選択
            remove_move = self.select_move()
        if contents["type"] == "random":
            remove_move = pickup(self.player.moves.moves)
        #技を忘れる
        self.player.moves.remove_move(remove_move)
        #UI表示
        self.texts([f"{self.player.name}は{remove_move.name}を忘れた！"])
        self.i += 1

    
    #--戦闘--#
    def battle(self,contents):
        #ページ送り
        self.next_page()
        #抽選
        if prob(100 - contents["prob"]):
            #お宝が見つからなかった場合の表示
            self.texts([contents["miss_text"]])
            return
        
        #モンスターを生成
        enemy = CStore().inst(contents["enemy_tag"])
        
        #戦闘開始前に状態変化を付与する場合
        if "effect" in contents:
            effect_data = contents["effect"]
            tag = effect_data["tag"]
            turn = effect_data["turn"] if "turn" in effect_data else None
            level = effect_data["level"] if "level" in effect_data else None
            effect = SEStore().inst(tag,turn,level)
            effect.set_master_and_source(enemy,effect_data["source"])
            enemy.status_effects.add_effect(effect)
            
        #戦闘を開始
        self.is_dead = Battle(self.player,enemy,contents["encount_text"]).get_result()

    #HP回復
    def recover(self,contents):
        if "rate" in contents:
            amount = int(self.player.stats.max_hp * (contents["rate"] / 100))
        elif "value" in contents:
            amount = contents["value"]
        self.player.recover_hp(amount)
        #UI表示
        self.texts([f"{self.player.name}のHPは{amount}回復した"])

    #ダメージ
    def damage(self,contents):
        self.player.damage(contents["value"])
        #UI表示
        self.texts([f"{self.player.name}は{contents["value"]}のダメージ"])
        self.is_dead = self.player.is_dead

    #--技リストから選択--#
    def select_move(self):

        #内部関数用変数
        ui = self.ui
        player = self.player
        selected_move = None

        #--技の確認--# 
        def move_list(page):
            #結果出力用変数
            nonlocal selected_move
            
            #このページの技の数
            move_count = len(player.moves.moves) - (page * 9)
            #最大ページ数
            max_page = (len(self.player.moves.moves) - 1) // 9
            #次のページがあるか確認
            last_page = (page == max_page)
            #前のページがあるか確認
            first_page = (page == 0)
            
            #UI表示
            result = enter(ui.move_list,max_num=move_count,args=[page],
                           is_next=True,is_before=True)
            
            if isinstance(result,str):
                # "":次のページへ
                if result == "":
                    move_list(0 if last_page else page + 1)
                # b: 前のページへ
                elif result == "b":
                    move_list(max_page if first_page else page - 1)
                #*1~9:技の詳細へ
                elif result[0] == "*":
                    move_info(page,num=result[1])
            # 数値
            else:
                # 1∼9:技の詳細へ
                if 1 <= result <= 9 and isinstance(result,int):
                    selected_move = player.moves.moves[page*9 + result - 1]
                   
                    
        #--攻撃技詳細--#
        def move_info(page,num):
            #技データを取得
            _move = player.moves.moves[page*9 + num - 1]
            #付与する状態の数を取得
            effect_cocunt = 0 if _move.effects is None else len(_move.effects)
            
            #UI表示
            result = enter(ui.move_info, max_num=effect_cocunt, args=[_move] ,is_next=True)
            # 数値
            if isinstance(result,int):
                # 1∼2:付与する状態の詳細確認へ
                if 1 <= result <= 2:
                    effect = _move.effects[result-1]
                    status_effect_info_from_move(page,num)
            else:
                #技一覧にもどる
                move_list(page)

        #--技の付与状態詳細--#
        def status_effect_info_from_move(effect,page,num):
            #UI表示
            enter(ui.status_effect_info_from_move,args=[effect])
            #技詳細にもどる
            move_info(page,num)

        #一覧表示
        move_list(page=0)
        return selected_move

    #--お宝リストから選択--#
    def select_treasure(self):
        
        #内部関数用変数
        ui = self.ui
        player = self.player
        selected_treasure = None

        #--お宝確認--# 
        def treasure_list(page):
            #結果出力用変数
            nonlocal selected_treasure
            
            #このページの技の数
            move_count = len(player.treasures.treasures) - (page * 9)
            #最大ページ数
            max_page = (len(self.player.treasures.treasures) - 1) // 9
            #次のページがあるか確認
            last_page = (page == max_page)
            #前のページがあるか確認
            first_page = (page == 0)
        
            #UI表示
            result = enter(ui.treasures_list,max_num=move_count,args=[page],
                       is_info=True,is_next=True,is_before=True)
        
            if isinstance(result,str):
                # "":次のページへ
                if result == "":
                    treasure_list(0 if last_page else page + 1)
                # b: 前のページへ
                elif result == "b":
                    treasure_list(page - 1)
                #*1~9:技の詳細へ
                elif result[0] == "*":
                    treasure_info(max_page if first_page else page,num=result[1])
            # 数値
            else:
                # 1∼9:各技を繰り出す
                if 1 <= result <= 9 and isinstance(result,int):
                    selected_treasure = player.treasures.treasures[page*9 + result - 1]
                
        #--お宝詳細--#
        def treasure_info(page,num):
            #技データを取得
            treasure = player.treasures.treasures[page*9 + num - 1]
            #付与する状態の数を取得
            effect_cocunt = 0 if treasure.effects is None else len(treasure.effects)
        
            #UI表示
            result = enter(ui.treasure_info, max_num=effect_cocunt, args=[treasure] ,is_next=True)
            # 数値
            if isinstance(result,int):
                # 1∼2:付与する状態の詳細確認へ
                if 1 <= result <= 2:
                    effect = treasure.effects[result-1]
                    status_effect_info_from_treasure(effect,page,num)
            else:
                #お宝確認にもどる
                treasure_list(page)
                    
        #--お宝の付与状態詳細--#
        def status_effect_info_from_treasure(effect,page,num):
            #UI表示
            enter(ui.status_effect_info_from_treasure,args=[effect])
            #お宝詳細にもどる
            treasure_info(page,num)

        #一覧表示
        treasure_list(page=0)
        return selected_treasure

    #--ページ送り--#
    def next_page(self):
        self.ui_texts = self.ui_texts[6:16] + [""] * 6
        self.i = sum([text != "" for text in self.ui_texts])