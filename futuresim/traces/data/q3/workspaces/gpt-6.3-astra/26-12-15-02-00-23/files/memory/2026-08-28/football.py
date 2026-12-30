"""Price changes in football markets. Game strength increments reflect
modest partial pooling of a two-game record with the preseason outlook.
City won 4-1 at Palace. Forest signed Delap but had a poor start.
"""
import numpy as np
for game,probs,change in [('United City',[.329,.267,.404],-.078),('Villa Forest',[.434,.286,.28],-.023)]:
    revised=np.array(probs)*np.exp([change,0,-change])
    print(game,(revised/revised.sum()).round(4))
