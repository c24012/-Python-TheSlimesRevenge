from datastores.chara_datastore import CharaDataStore as CStore
from castle.floor.floor import Floor

result = Floor(CStore().inst("slime")).get_result()
if result:
    print("魔王を倒した")
else:
    print("スライムは倒れてしまった")