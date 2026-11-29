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
        texts.append([1,text.text(f"お宝を発見した！何を持っていく？",head=1)])

        for i in range(3):
            name = treasures[i][0].name
            rarity = treasures[i][1]
            texts.append([3+i,text.tab(f"{1+i}:{name}",f"{rarity_text[rarity]}",width=26,head=3)])
        texts.append([7,text.text("(*番号:詳細)",head=36)])
        #改行を挿入
        info = text.place_strings_at_lines(texts,line_count=8)
        self.show_panel(info,"お宝採集",redo)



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