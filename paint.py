# Melukis karakter PERSIS dengan painter asli kit (chars/cast.py + rig/toonparts.py)
import sys,os,json,shutil,glob
K=glob.glob('/home/claude/kit/*/rick-style-short/kit/rick-match/stories/01-salted-cows')[0]
sys.path.insert(0,K+'/rig'); import toonparts as T; import cast
print(sorted(cast.EXPR['shock']))
out={}
for r in ['hand1','hand3','he_suit','buyer','x11','x5']:
    d=f'web/chars/{r}';os.makedirs(d,exist_ok=True)
    for n in ['body','head','hat','tails']:
        p=f'{K}/rig/parts/{r}/{n}.png'
        if os.path.exists(p): shutil.copy(p,d)
    for e in ['smirk','sly','grin','shock','proud','laugh','panic','sad','wink']:
        T.paint_face(T.spec_of(r),160,dict(cast.EXPR[e]),f'{d}/f_{e}.png')
        b=dict(cast.EXPR[e]);b['eo']=0.0
        T.paint_face(T.spec_of(r),160,b,f'{d}/b_{e}.png')
    sp=T.spec_of(r)
    out[r]=dict(geom=T.geom(sp),hat=os.path.exists(d+'/hat.png'),tails=os.path.exists(d+'/tails.png'))
json.dump(out,open('web/chars.json','w'))
