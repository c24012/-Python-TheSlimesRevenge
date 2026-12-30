from ui import Panel,Text

panel = Panel()
text = Text()

class BattleUI:
    def __init__(self,player,enemy):
        self.player = player
        self.enemy = enemy
                
    #--遭遇--#
    def encount(self,message, redo=False):
        texts = []
        texts.append([2,text.center(f"{self.enemy.name}が現れた！")])
        if message is not None:
            texts.append([5,text.center(message)])
        else:
            texts.append([5,text.center(self.enemy.encount_ms)])
        texts.append([7,text.text("(Enter)",head=40)])
        #改行を挿入
        info = text.place_strings_at_lines(texts,line_count=8)
        self.show_panel(info,"戦闘",redo)
        
    #--ターン開始--#
    def turn_start(self,is_player,battle_turn,redo=False):
        name = self.player.name if is_player else self.enemy.name
        texts = []
        texts.append([2,text.center(f"{battle_turn}ターン目")])
        texts.append([4,text.center(f"{name}のターン！")])
        texts.append([7,text.text("(Enter)",head=40)])
        #改行を挿入
        info = text.place_strings_at_lines(texts,line_count=8)
        self.show_panel(info,"戦闘",redo)
        
    #--バトル終了--#
    def battle_end(self,message,redo=False):
        texts = []
        texts.append([3,text.center(message)])
        texts.append([7,text.text("(Enter)",head=40)])
        #改行を挿入
        info = text.place_strings_at_lines(texts,line_count=8)
        self.show_panel(info,"戦闘",redo)
        
    #--6行までのテキスト表示--#
    def free(self,message,redo=False):
        texts = []
        if len(message) <= 2:
            for i in range(len(message)):
                texts.append([2+(i*2),text.text(message[i],head=3)])
        elif len(message) <= 3:
            for i in range(len(message)):
                texts.append([1+(i*2),text.text(message[i],head=3)])
        elif len(message) <= 5:
            for i in range(len(message)):
                if i == 0:
                    texts.append([1,text.text(message[0],head=3)])
                else:
                    texts.append([i+2,text.text(message[i],head=3)])
        elif len(message) == 6:
            for i in range(6):
                texts.append([i+1,text.text(message[i],head=3)])
        else:
            raise ValueError(f"6行以上のメッセージは表示できません\n{message}")
        
        texts.append([7,text.text("(Enter)",head=40)])
        #改行を挿入
        info = text.place_strings_at_lines(texts,line_count=8)
        self.show_panel(info,"戦闘",redo)
        
    #-- ↓ プレイヤーのコマンド選択 ↓ --#
        
    #--行動選択--#
    def select_action(self,redo=False):
        move_name,parsent = self.enemy.get_planned_move(is_get_parsent=True)

        texts = []
        texts.append([1,f" {self.player.name}の行動"])
        texts.append([2,f" (敵行動予測:{move_name} {parsent}%)"])
        texts.append([4,text.horiz(["1: 戦う","2: 状態変化"],head=2)])
        texts.append([6,text.horiz(["3: 能力変化","4: お宝確認"],head=2)])
        #改行を挿入
        info = text.place_strings_at_lines(texts,line_count=8)
        self.show_panel(info,"戦闘",redo)
        
    #--戦う--#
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
        texts.append([6,text.text("(*番号:詳細)",head=35)])
        texts.append([7,text.horiz_alignment("(b:前,0:もどる)",f"{page+1} / {max_page}","(Enter:次)")])
        #改行を挿入
        info = text.place_strings_at_lines(texts,line_count=8)
        self.show_panel(info,"技選択",redo)
        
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
        
    #--状態変化確認 対象選択--#
    def select_check_status_effect(self,redo=False):
        texts = []
        texts.append([1,f" {self.player.name}の行動"])
        texts.append([3,text.text("1: 自分の状態変化を確認",head=2)])
        texts.append([5,text.text("2: 相手の状態変化を確認",head=2)])
        texts.append([7,text.text("(0:もどる)",head=1)])
        #改行を挿入
        info = text.place_strings_at_lines(texts,line_count=8)
        self.show_panel(info,"戦闘",redo)
        
    #--状態変化確認--#
    def check_status_effect(self,page,is_player,redo=False):
        if is_player:
            effects = self.player.status_effects.effects[0+(page*5):5+(page*5)]
            max_page = (len(self.player.status_effects.effects) - 1) // 5 + 1
        else:
            effects = self.enemy.status_effects.effects[0+(page*5):5+(page*5)]
            max_page = (len(self.enemy.status_effects.effects) - 1) // 5 + 1
        
        level_texts = [""]*5
        left_turn_texts = [""]*5
        for i in range(len(effects)):
            if effects[i].level is None:
                pass
            else:
                level_texts[i] = f"Lv{effects[i].level}"
            if effects[i].turn is None:
                left_turn_texts[i] = ""
            else:
                left_turn_texts[i] = f"残り{effects[i].turn}ターン"
        
        effects_texts = [""]*5
        for i in range(5):
            if len(effects) > i:
                effects_texts[i] = (f"{i+1}" + ":" +
                     text.horiz_free([[effects[i].name,0],[level_texts[i],20],[left_turn_texts[i],25]]))
                
        texts = []
        texts.append([1,text.text(effects_texts[0],head=1)])
        texts.append([2,text.text(effects_texts[1],head=1)])
        texts.append([3,text.text(effects_texts[2],head=1)])
        texts.append([4,text.text(effects_texts[3],head=1)])
        texts.append([5,text.text(effects_texts[4],head=1)])
        texts.append([6,text.text("(番号:詳細)",head=36)])
        texts.append([7,text.horiz_alignment("(b:前,0:もどる)",f"{page+1} / {max_page}","(Enter:次)")])
        #改行を挿入
        info = text.place_strings_at_lines(texts,line_count=8)
        self.show_panel(info,"状態変化 "+(self.player.name if is_player else self.enemy.name),redo)
        
    #--状態詳細--#
    def status_effect_info(self,page,is_player,num,redo=False):
        
        if is_player:
            effect = self.player.status_effects.effects[page*5 + num - 1]
        else:
            effect = self.enemy.status_effects.effects[page*5 + num - 1]
            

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
        #-[+,-]の表示-#
        def modi_text(level):
            if level > 0:
                return "+" * level
            elif level < 0:
                return "-" * abs(level)
            else:
                return ""
            
        #表示するデータを取得
        stats_text = ("攻撃","防御","魔力","魔防","俊敏")
        stats_type = ("at","df","mg","md","sp")
        player_stats = [self.player.stats.get_state(_type) for _type in stats_type]
        player_modi = [self.player.modifiers.get_modi(_type) for _type in stats_type]
        enemy_stats = [self.enemy.stats.get_state(_type) for _type in stats_type]
        enemy_modi = [self.enemy.modifiers.get_modi(_type) for _type in stats_type]
        
        texts = []
        texts.append([1,text.horiz([f"[{self.player.name}]",f"[{self.enemy.name}]"],head=2)])
        for i in range(5):
            texts.append([i+2,text.horiz([text.tab(f"{stats_text[i]} {player_stats[i]}",f"{modi_text(player_modi[i])}",width=10),
                                    text.tab(f"{stats_text[i]}：{enemy_stats[i]}",f"{modi_text(enemy_modi[i])}",width=10)],head=2)])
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
    
    #-- ↑ プレイヤーのコマンド選択 ↑ --#
    
    #--技の習得--#
    def learn_move(self,moves,redo=False):
        texts = []
        texts.append([1,f" どの技を模倣する？"])
        for i in range(len(moves)):
            texts.append([3+i,text.horiz_free([[f"{1+i}:{moves[i].name}",2],[f"消費ST {moves[i].st}",16]])])
        texts.append([7,text.text("(*番号:詳細)",head=36)])
        #改行を挿入
        info = text.place_strings_at_lines(texts,line_count=8)
        self.show_panel(info,"技の習得",redo)
    
    #--シーン(共通)--#
    def get_scene(self,player,enemy):
        #各行のテキスト作成
        texts = []
        texts.append([1,text.horiz([player.name,enemy.name])])
        texts.append([2,text.horiz([f"HP{text.gage(player.stats.hp,player.stats.max_hp)}",
                                   f"HP{text.gage(enemy.stats.hp,enemy.stats.max_hp)}"])])
        texts.append([3,text.horiz_right([f"{player.stats.hp}/{player.stats.max_hp}",
                                    f"{enemy.stats.hp}/{enemy.stats.max_hp}"],head=22)])
        
        texts.append([4,text.horiz([f"ST{text.gage(player.stats.st,player.stats.max_st)}",
                                   f"ST{text.gage(enemy.stats.st,enemy.stats.max_st)}"])])
        texts.append([5,text.horiz_right([f"{player.stats.st}/{player.stats.max_st}",
                                    f"{enemy.stats.st}/{enemy.stats.max_st}"],head=22)])

        #改行を挿入
        result = text.place_strings_at_lines(texts,line_count=7)
        return result
    
    #--UIを表示--#
    def show_panel(self,info,frame,redo):
        #シーンテキストを取得
        scene = self.get_scene(self.player,self.enemy)
        #パネルにシーンテキスト、詳細テキスト、フレームテキストを設定
        panel.set_panel(scene,info,frame)
        #パネルを画面に表示
        panel.view(redo)
