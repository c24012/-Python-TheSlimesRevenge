import unicodedata
import random
import json

#--文字数取得(全角は2文字扱い)--#
def text_width(text):
    count = 0
    for c in text:
        count += 2 if unicodedata.east_asian_width(c) in 'FWA' else 1
    return count

#--入力処理--#
def enter(ui_method,max_num=0,args=None,is_info=False,is_back=False,is_next=False,is_before=False,is_closed=False):
    is_redo = False
    while(True):
        if args is None:
            ui_method(is_redo)
        else:
            ui_method(*args,is_redo)
        if max_num == 0:
            input()
            return
        else:
            try:
                value = input()
                #*n:詳細
                if is_info and value != "" and value[0] == "*" and len(value) > 1:
                    if 1 <= int(value[1]) <= max_num:
                        return value
                #0:もどる
                elif is_back and value == "0":
                    return 0
                #b:前のページ
                elif is_before and value == "b":
                    return value
                #"":次のページ
                elif is_next and value == "":
                    return value
                #y/n:2択質問
                elif is_closed and (value == "y" or value == "n"):
                    return value
                #指定内の数値
                elif 1 <= int(value) <= max_num:
                    return int(value)
                else:
                    is_redo = True
            except ValueError:
                is_redo = True
                
#--確率--#
def prob(persent):
    num = random.randint(1, 100)
    return num <= int(persent)
    
#--重み付き確率--#
def choice(items,count=1):
    elements,weights = map(list,zip(*items))
    if count == 1:
        return random.choices(elements,weights=weights)[0]
    else:
        choices = []
        for i in range(count):
            sumple = random.choices(elements,weights=weights)[0]
            weights.remove(weights[elements.index(sumple)])
            elements.remove(sumple)
            choices.append(sumple)
        return choices
            
#--JSON読み込み--#
def load_json(file_path):
    with open(f"datastores/loot_tables/{file_path}", 'r', encoding='utf-8') as f:
        return json.load(f)

treasures_data = load_json(f"floors/floor_1.json")["treasures"]
treasures_weights = []
for treasure in treasures_data:
    if treasure["rarity"] == "common":
        treasures_weights.append((treasure, 60))
    elif treasure["rarity"] == "rare":
        treasures_weights.append((treasure, 30))
    elif treasure["rarity"] == "superrare":
        treasures_weights.append((treasure, 10))
choice_result = choice(treasures_weights,count=3)
print([(data["tag"],data["rarity"]) for data in choice_result])
        
        
        
        
        
        
        