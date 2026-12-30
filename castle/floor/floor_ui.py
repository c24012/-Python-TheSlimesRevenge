from ui import Panel,Text

panel = Panel()
text = Text()
floor_text = {1:"１",2:"２",3:"３",4:"４",5:"５",6:"６",7:"７",8:"８",9:"９",10:"最上"}

class FloorUI:
    def __init__(self,player,floor):
        self.player = player
        self.floor = floor
            
    def get_f(self):
        return floor_text[self.floor[0]]
    
    #--入り--#
    def enter_floor(self,redo=False):
        texts = []
        texts.append([3,text.center(f"{self.player.name}は{self.get_f()}階にたどり着いた")])
        texts.append([7,text.text("(Enter)",head=40)])
        #改行を挿入
        info = text.place_strings_at_lines(texts,line_count=8)
        self.show_panel(info,f"{self.get_f()}階",redo)

    #--部屋入り--#
    def enter_room(self,room_num,redo=False):
        texts = []
        texts.append([3,text.center(f"{self.player.name}は[ {room_num} ]の部屋の探索に向かった")])
        texts.append([7,text.text("(Enter)",head=40)])
        #改行を挿入
        info = text.place_strings_at_lines(texts,line_count=8)
        self.show_panel(info,f"{self.get_f()}階",redo)

    #--部屋無効--#
    def empty_room(self,room_num,redo=False):
        texts = []
        texts.append([3,text.center(f"[ {room_num} ]の部屋にはもう何もなかった")])
        texts.append([7,text.text("(Enter)",head=40)])
        #改行を挿入
        info = text.place_strings_at_lines(texts,line_count=8)
        self.show_panel(info,f"{self.get_f()}階",redo)
        
    #--休憩部屋確認--#
    def is_rest(self,redo=False):
        texts = []
        texts.append([2,text.center("休憩できそうな部屋を見つけた！")])
        texts.append([3,text.center("休憩していこうか？(1部屋につき1度のみ)")])
        texts.append([5,text.center("(y:休憩する / n:もどる)")])
        #改行を挿入
        info = text.place_strings_at_lines(texts,line_count=8)
        self.show_panel(info,f"{self.get_f()}階",redo)

    #--休憩部屋で回復--#
    def rest_area(self,hp,st,redo=False):
        texts = []
        texts.append([1,text.text(f"{self.player.name}は少し休憩することにした",head=1)])
        i = 3
        if hp > 0:
            texts.append([i,text.text(f"HPが{hp}回復した",head=2)])
            i += 2
        if st > 0:
            texts.append([i,text.text(f"STが{st}回復した",head=2)])
        texts.append([7,text.text("(Enter)",head=40)])
        #改行を挿入
        info = text.place_strings_at_lines(texts,line_count=8)
        self.show_panel(info,f"{self.get_f()}階",redo)

    #--階段--#
    def stairs(self,redo=False):
        texts = []
        texts.append([2,text.center("上に進む階段を見つけた！")])
        texts.append([3,text.center("次の階に進む？")])
        texts.append([5,text.center(f"(y:進む / n:もどる)")])
        texts.append([7,text.text("(Enter)",head=40)])
        #改行を挿入
        info = text.place_strings_at_lines(texts,line_count=8)
        self.show_panel(info,f"{self.get_f()}階",redo)

    #--次の階へ--#
    def next_floor(self,redo=False):
        texts = []
        texts.append([3,text.center(f"{self.player.name}は次の階へ進んだ")])
        texts.append([7,text.text("(Enter)",head=40)])
        #改行を挿入
        info = text.place_strings_at_lines(texts,line_count=8)
        self.show_panel(info,f"{self.get_f()}階",redo)
        
        
		
    #-- ↓ プレイヤーのコマンド選択 ↓ --#
    
    #--行動選択--#
    def select_action(self,redo=False):
        texts = []
        texts.append([1,text.text("なにをする？",head=1)])
        texts.append([3,text.horiz(["1: 探索","2: 技確認"],head=3)])
        texts.append([5,text.horiz(["3: 能力確認","4: お宝確認"],head=3)])
        texts.append([7,text.text("(0:リタイア)",head=1)])
        #改行を挿入
        info = text.place_strings_at_lines(texts,line_count=8)
        self.show_panel(info,f"{self.get_f()}階",redo)

	#--部屋選択--#
    def select_room(self,rooms,redo=False):
        texts = []
        room_num = []
        battle_room = []
        treasure_room = []
        event_room = []
        rest_room = []
        next_room = None
        for i in range(len(rooms)):
            if rooms[i][0] == "treasure":
                num = i+1 if rooms[i][1] else "?"
                treasure_room.append(num)
            elif rooms[i][0] == "event":
                num = i+1 if rooms[i][1] else "?"
                event_room.append(num)
            elif rooms[i][0] == "rest":
                if rooms[i][1]:
                    num = [i+1,(f"(x)" if rooms[i][2] else f"(o)")]
                else:
                    num = ["?",""]
                rest_room.append(num)
            elif rooms[i][0] == "next":
                next_room = i+1 if rooms[i][1] else "?"
            else:
                num = i+1 if rooms[i][1] else "?"
                battle_room.append(num)
            room_num.append(f"- {i+1} -" if rooms[i][1] else f"  {i+1}  ")
        texts.append([1,text.text(f"|{room_num[0]}|{room_num[1]}|{room_num[2]}|     戦闘: {battle_room[0]} , {battle_room[1]}",head=3)])
        texts.append([2,text.text(f"-------------------     お宝: {treasure_room[0]} , {treasure_room[1]}",head=3)])
        texts.append([3,text.text(f"|{room_num[3]}|{room_num[4]}|{room_num[5]}|     イベント: {event_room[0]} , {event_room[1]}",head=3)])
        texts.append([4,text.text(f"-------------------     休憩: {rest_room[0][0]}{rest_room[0][1]} , {rest_room[1][0]}{rest_room[1][1]}",head=3)])
        texts.append([5,text.text(f"|{room_num[6]}|{room_num[7]}|{room_num[8]}|     階段: {next_room}",head=3)])
        texts.append([7,text.text("(0:もどる)",head=1)])
        #改行を挿入
        info = text.place_strings_at_lines(texts,line_count=8)
        self.show_panel(info,f"{self.get_f()}階",redo)

    #--部屋選択確認--#
    def is_enter_room(self,room_num,redo=False):
        texts = []
        texts.append([2,text.center(f"[ {room_num} ]の部屋を探索しますか？")])
        texts.append([5,text.center(f"(Enter,y:探索 / 0,n:やめる)")])
        #改行を挿入
        info = text.place_strings_at_lines(texts,line_count=8)
        self.show_panel(info,"探索",redo)
        
    #--技確認--#
    def move_list(self,page,redo=False):
        
        moves = self.player.moves.moves[0+(page*9):9+(page*9)]
        move_texts = [""]*9
        for i in range(9):
            if len(moves) > i:
                move_texts[i] = (f"{i+1}:{text.tab(moves[i].name,f'ST{moves[i].st}',width=15)}")
        max_page = (len(self.player.moves.moves) - 1) // 9 + 1
                
        texts = []
        texts.append([1,text.horiz([move_texts[0],move_texts[5]],head=1)])
        texts.append([2,text.horiz([move_texts[1],move_texts[6]],head=1)])
        texts.append([3,text.horiz([move_texts[2],move_texts[7]],head=1)])
        texts.append([4,text.horiz([move_texts[3],move_texts[8]],head=1)])
        texts.append([5,text.horiz([move_texts[4],""],head=1)])
        texts.append([6,text.text("(番号:詳細)",head=36)])
        texts.append([7,text.horiz_alignment("(b:前,0:もどる)",f"{page+1} / {max_page}","(Enter:次)")])
        #改行を挿入
        info = text.place_strings_at_lines(texts,line_count=8)
        self.show_panel(info,"技確認",redo)
        
    #--技詳細--#
    def move_info(self,move,redo=False):
        power = f"{move.power}" if move.category != "special" else " -"
        acc = f"{move.acc}" if move.category == "physical" else " -"
        category_text = {"physical":"物理","magical":"魔法","special":"特殊"}
        
        texts = []
        texts.append([1,
            text.horiz_free([[f"[ {move.name} ]",1],[f"{category_text[move.category]}",22],
                                            [f"威力:{power}",28],[f"命中:{acc}",38]])])
        
        for i in range(len(move.info)):
            texts.append([3+i,text.text(move.info[i],head=3)])
            
        if move.effects is not None:
            effect_texts = ""
            effect_texts += f"(1:{move.effects[0].instance_effect().name}"
            if len(move.effects) == 2:
                effect_texts += f",2:{move.effects[0].instance_effect().name}"
            effect_texts += ")"
            texts.append([6,text.horiz_free([[effect_texts,2],["(番号:詳細)",36]])])
        
        texts.append([7,text.text("(Enter)",head=40)])
        
        #改行を挿入
        info = text.place_strings_at_lines(texts,line_count=8)
        self.show_panel(info,"技詳細",redo)
        
    #--技の付与状態詳細--#
    def status_effect_info_from_move(self,effect_class,redo=False):

        effect = effect_class.instance_effect()

        category_text = ""
        if effect.category is None:
            pass
        elif effect.category == "buff":
            category_text = "[強化] "
        elif effect.category == "debuff":
            category_text = "[弱化] "
        elif effect.category == "mixed":
            category_text = "[混合] "

        type_text =""
        if effect.turn is not None and effect.level is not None:
            type_text = "ターンX , Lv:X"
        elif effect.turn is not None:
            type_text = "ターンX"
        else:
            type_text = "Lv:X"
        
        texts = []
        texts.append([1,text.horiz_free([[f"[ {effect.name} ]",1],[category_text + type_text,20]])])

        if effect.effects is not None:
            effect_texts = ""
            effect_texts += f"(1:{effect.effects[0].instance_effect().name}"
            if len(effect.effects) == 2:
                effect_texts += f",2:{effect.effects[0].instance_effect().name}"
            effect_texts += ")"
            texts.append([6,text.horiz_free([[effect_texts,2],["(番号:詳細)",36]])])
        
        for i in range(len(effect.info)):
            texts.append([3+i,text.text(effect.info[i],head=3)])
        
        texts.append([7,text.text("(Enter)",head=40)])
        #改行を挿入
        info = text.place_strings_at_lines(texts,line_count=8)
        self.show_panel(info,"状態詳細",redo)
        
    #--能力確認--#
    def check_stats(self,redo=False):
        #表示するデータを取得
        base = self.player.base_stats.get_all_state()
        modi = self.player.get_treasures_stats()

        for k,v in base.items():
            if k in modi:
                base[k] = max(base[k] + modi[k],1)
        #base = {k:(max(v + (modi[k] if (k in modi) else 0)),1) for k,v in base.items()}
        #"+","-"の表記
        modi = {k:(f"+{v}" if v >= 0 else f"{v}") for k,v in modi.items()}
        
        texts = []
        texts.append([1,text.horiz([text.tab(f"(合計)","(お宝)",width=11),text.tab(f"(合計)","(お宝)",width=11)],head=2)])
        texts.append([2,text.horiz([text.tab_right(text.tab_right("HP",f"{base['max_hp']}",width=6),f"{modi['max_hp']}",width=8),
                                    text.tab_right(text.tab_right("ST",f"{base['max_st']}",width=6),f"{modi['max_st']}",width=8)],head=2)])
        
        texts.append([4,text.horiz([text.tab_right(text.tab_right("攻撃",f"{base['at']}",width=4),f"{modi['at']}",width=8),
                                    text.tab_right(text.tab_right("防御",f"{base['df']}",width=4),f"{modi['df']}",width=8)],head=2)])
        texts.append([5,text.horiz([text.tab_right(text.tab_right("魔力",f"{base['mg']}",width=4),f"{modi['mg']}",width=8),
                                    text.tab_right(text.tab_right("魔防",f"{base['md']}",width=4),f"{modi['md']}",width=8)],head=2)])
        texts.append([6,text.tab_right(text.tab_right("俊敏",f"{base['sp']}",width=4),f"{modi['sp']}",width=8,head=2)])
        
        texts.append([7,text.text("(Enter)",head=40)])
        
        #改行を挿入
        info = text.place_strings_at_lines(texts,line_count=8)
        self.show_panel(info,"能力確認",redo)
        
    #--お宝確認--#
    def treasures_list(self,page,redo=False):
        
        treasures = self.player.treasures.treasures[0+(page*9):9+(page*9)]
        treasure_texts = [""]*9
        for i in range(9):
            if len(treasures) > i:
                treasure_texts[i] = (f"{i+1}:{treasures[i].name}")
        max_page = (len(self.player.treasures.treasures) - 1) // 9 + 1
                
        texts = []
        texts.append([1,text.horiz([treasure_texts[0],treasure_texts[5]],head=1)])
        texts.append([2,text.horiz([treasure_texts[1],treasure_texts[6]],head=1)])
        texts.append([3,text.horiz([treasure_texts[2],treasure_texts[7]],head=1)])
        texts.append([4,text.horiz([treasure_texts[3],treasure_texts[8]],head=1)])
        texts.append([5,text.horiz([treasure_texts[4],""],head=1)])
        texts.append([6,text.text("(番号:詳細)",head=36)])
        texts.append([7,text.horiz_alignment("(b:前,0:もどる)",f"{page+1} / {max_page}","(Enter:次)")])
        #改行を挿入
        info = text.place_strings_at_lines(texts,line_count=8)
        self.show_panel(info,"お宝確認",redo)
        
    #--お宝詳細--#
    def treasure_info(self,treasure,redo=False):
        texts = []
        texts.append([1,text.text(f" [ {treasure.name} ]")])
        
        for i in range(len(treasure.info)):
            texts.append([3+i,text.text(treasure.info[i],head=3)])
            
        if treasure.effects is not None:
            effect_texts = ""
            effect_texts += f"(1:{treasure.effects[0].instance_effect().name}"
            if len(treasure.effects) == 2:
                effect_texts += f",2:{treasure.effects[0].instance_effect().name}"
            effect_texts += ")"
            texts.append([6,text.horiz_free([[effect_texts,2],["(番号:詳細)",36]])])
        
        texts.append([7,text.text("(Enter)",head=40)])
        
        #改行を挿入
        info = text.place_strings_at_lines(texts,line_count=8)
        self.show_panel(info,"お宝詳細",redo)
    
    #--お宝の付与状態詳細--#
    def status_effect_info_from_treasure(self,effect_class,redo=False):

        effect = effect_class.instance_effect()

        category_text = ""
        if effect.category is None:
            pass
        elif effect.category == "buff":
            category_text = "[強化] "
        elif effect.category == "debuff":
            category_text = "[弱化] "
        elif effect.category == "mixed":
            category_text = "[混合] "

        type_text =""
        if effect.turn is not None and effect.level is not None:
            type_text = "ターンX , Lv:X"
        elif effect.turn is not None:
            type_text = "ターンX"
        else:
            type_text = "Lv:X"
        
        texts = []
        texts.append([1,text.horiz_free([[f"[ {effect.name} ]",1],[category_text + type_text,20]])])
        
        for i in range(len(effect.info)):
            texts.append([3+i,text.text(effect.info[i],head=3)])

        if effect.effects is not None:
            effect_texts = ""
            effect_texts += f"(1:{effect.effects[0].instance_effect().name}"
            if len(effect.effects) == 2:
                effect_texts += f",2:{effect.effects[0].instance_effect().name}"
            effect_texts += ")"
            texts.append([6,text.horiz_free([[effect_texts,2],["(番号:詳細)",36]])])
        
        texts.append([7,text.text("(Enter)",head=40)])
        #改行を挿入
        info = text.place_strings_at_lines(texts,line_count=8)
        self.show_panel(info,"状態詳細",redo)

    #--リタイア--#
    def retire(self,redo=False):
        texts = []
        texts.append([2,text.center(f"挑戦を諦めてゲームを終了しますか？")])
        texts.append([5,text.center(f"(y:諦める / n:もどる)")])
        #改行を挿入
        info = text.place_strings_at_lines(texts,line_count=8)
        self.show_panel(info,"リタイア",redo)
    
    #-- ↓ シーン共通関数 ↓ --#
        
    #--シーン--#
    def get_scene(self,player):
        #各行のテキスト作成
        texts = []
        texts.append([1,text.text(f"-魔王城:{self.get_f()}階-")])
        texts.append([3,text.text(f"{player.name}",head=1)])
        texts.append([4,text.tab(text.tab_right("HP:",f"{player.stats.hp}/{player.stats.max_hp}",width=9),
                                 text.gage(player.stats.hp,player.stats.max_hp),width=13,head=1)])
        texts.append([5,text.tab(text.tab_right("ST:",f"{player.stats.st}/{player.stats.max_st}",width=9),
                                 text.gage(player.stats.st,player.stats.max_st),width=13,head=1)])

        #改行を挿入
        result = text.place_strings_at_lines(texts,line_count=7)
        return result
    
    #--UIを表示--#
    def show_panel(self,info,frame,redo):
        #シーンテキストを取得
        scene = self.get_scene(self.player)
        #パネルにシーンテキスト、詳細テキスト、フレームテキストを設定
        panel.set_panel(scene,info,frame)
        #パネルを画面に表示
        panel.view(redo)
