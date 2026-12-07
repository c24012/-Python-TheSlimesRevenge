from common import prob

class BaseEvent:
    def __init__(self):
        self.texts = None       #イベント内の文章
        self.choices = None     #選択肢

    def start(self):
        pass