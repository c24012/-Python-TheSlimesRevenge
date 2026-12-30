import unicodedata
import random
import json
from pathlib import Path

#--文字数取得(全角は2文字扱い)--#
def text_width(text):
    count = 0
    for c in text:
        count += 2 if unicodedata.east_asian_width(c) in 'FWA' else 1
    return count

#--文字を指定文字数で改行--#
def split_text(text,max_length=46,indent=0):
    current_length = 0
    texts = []
    line = ""
    group = ""
    group_length = 0
    for char in text:
        _char = char
        char_length = 2 if unicodedata.east_asian_width(char) in 'FWA' else 1
        #"["が出てきたら次の"]"までを一つのグループにする
        if _char == "[" or group != "":
            group += _char
            group_length += char_length
            if _char == "]":
                _char = group
                group = ""
                char_length = group_length
                group_length = 0
            else:
                continue

        if current_length + char_length > max_length - (indent if len(texts) > 0 else 0):
            if indent > 0 and len(texts) > 0:
                line = " " * indent + line
            texts.append(line)
            line = _char
            current_length = char_length
        else:
            line += _char
            current_length += char_length
    if indent > 0 and len(texts) > 0:
        line = " " * indent + line
    texts.append(line)  # 最後の行を追加
    return texts

#--入力処理--#
def enter(ui_method,max_num=0,args=None,is_info=False,is_back=False,is_next=False,is_before=False,is_closed=False):
    is_redo = False
    while(True):
        if args is None:
            ui_method(is_redo)
        else:
            ui_method(*args,is_redo)
        if max_num == 0 and not is_closed:
            input()
            return 0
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
    
#--重み付き抽選--#
def choice(items:list|dict,count=1):
    _items = items
    if type(items) is dict:
        _items = map(list,items.items())
    elements,weights = map(list,zip(*_items))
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

#--重みなし抽選(1つ)--#
def pickup(items):
    return random.choice(items)
            
#--JSON読み込み--#
def load_json(file_path):
    BASE_DIR = Path(__file__).resolve().parent
    DATASTORES_DIR = BASE_DIR / "datastores"
    with open(DATASTORES_DIR / file_path, 'r', encoding='utf-8') as f:
        return json.load(f)

        
        
        
        
        
        
        