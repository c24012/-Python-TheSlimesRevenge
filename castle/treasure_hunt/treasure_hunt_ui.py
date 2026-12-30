from ui import Panel,Text

panel = Panel()
text = Text()
floor_text = {1:" 1",2:" 2",3:" 3",4:" 4",5:" 5",6:" 6",7:" 7",8:" 8",9:" 9",10:"最上"}
rarity_text = {"common":"","rare":"レア","superrare":"超レア"}

class TreasureHuntUI:
    def __init__(self,player,floor):
            self.player = player
            self.floor = floor

    def get_f(self):
            return floor_text[self.floor]

    #--入り--#
    def start_treasure_hunt(self,redo=False):
        texts = []
        texts.append([3,text.center(f"{self.player.name}はお宝を探すことにした")])
        texts.append([7,text.text("(Enter)",head=40)])
        #改行を挿入
        info = text.place_strings_at_lines(texts,line_count=8)
        self.show_panel(info,f"{self.get_f()}階",redo)

    #--お宝選択--#
    def select_treasure(self,treasures,redo=False):
        texts = []
        texts.append([1,text.text(f"お宝部屋のようだ！何を持っていく？",head=1)])

        for i in range(3):
            name = treasures[i][0].name
            rarity = treasures[i][1]
            texts.append([3+i,text.tab(f"{1+i}:{name}",f"{rarity_text[rarity]}",width=26,head=3)])
        texts.append([7,text.text("(*番号:詳細)",head=36)])
        #改行を挿入
        info = text.place_strings_at_lines(texts,line_count=8)
        self.show_panel(info,"お宝部屋",redo)

    #--お宝入手--#
    def got_a_treasure(self,treasure,redo=False):
        texts = []
        texts.append([2,text.text(f"「{treasure.name}」を手に入れた！",head=1)])
    
        texts.append([7,text.text("(Enter)",head=40)])
        #改行を挿入
        info = text.place_strings_at_lines(texts,line_count=8)
        self.show_panel(info,"お宝部屋",redo)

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

        type_text =""
        if effect.turn is not None and effect.level is not None:
            type_text = "ターンX , Lv:X"
        elif effect.turn is not None:
            type_text = "ターンX"
        else:
            type_text = "Lv:X"
        
        texts = []
        texts.append([1,text.horiz_free([[f"[ {effect.name} ]",1],[type_text,20]])])
        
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