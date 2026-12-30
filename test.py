from castle.battle.battle import Battle
from datastores.chara_datastore import CharaDataStore as CStore
from castle.floor.floor import Floor

Battle(CStore().inst("slime"),CStore().inst("cockatrice"))
