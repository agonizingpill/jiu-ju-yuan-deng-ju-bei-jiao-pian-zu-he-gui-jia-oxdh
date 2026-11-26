import numpy as np
from sklearn.decomposition import NMF

def calculate(data):
    if data.get('kind') == 'holdout':
        return holdout(data)
    model=NMF(n_components=2,init='nndsvda',max_iter=1000,random_state=24)
    model.fit(data['history'])
    observation=np.asarray([data['target']['bands']])
    coeff=model.transform(observation)
    approximate=coeff@model.components_
    return {'coefficients':coeff[0].round(4).tolist(),'dominant':int(coeff.argmax())+1,
            'mean_error':round(float(np.mean(abs(approximate-observation))),5),'references':len(data['history'])}

def holdout(data):
    model=NMF(n_components=2,init='nndsvda',max_iter=1000,random_state=24)
    model.fit([row['bands'] for row in data['training']])
    reels={}
    for reel,sample in data['samples'].items():
        observation=np.asarray([sample['bands']])
        coeff=model.transform(observation)
        approximate=coeff@model.components_
        reels[reel]={'curve':sample['code'],
                     'mean_error':round(float(np.mean(abs(approximate-observation))),5)}
    worst=max(reels,key=lambda reel: reels[reel]['mean_error'])
    return {'reels':reels,'worst_reel':worst,'worst_error':reels[worst]['mean_error'],
            'error_limit':data['error_limit'],'passed':reels[worst]['mean_error']<=data['error_limit'],
            'references':len(data['training'])}
