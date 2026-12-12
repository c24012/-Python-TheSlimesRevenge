#技が持つ状態付与のデータ
class StatusEffectData:
    def __init__(self,tag,target,acc=100,turn=None,level=None):
        from datastores.status_effect_datastore import StatusEffectDataStore as SEStore
        self.effect = SEStore().get_class(tag)
        self.target = target
        self.acc = acc
        self.turn = turn
        self.level= level
        
    def instance_effect(self):
        return self.effect(turn=self.turn,level=self.level)