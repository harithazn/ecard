# the small plants that grow at the water's edge, and the ferns the owner chose
src=open('scene2.py').read();i=src.index('# ---- the pond.');exec(src[:i])
def reed(n,sd):
    p=Q(26,34);Rr=np.random.default_rng(sd)
    for i in range(n): a=1.57+(i-(n-1)/2)*.16+Rr.normal()*.03;L=22+Rr.integers(-3,5);p.leaf(13+(i-(n-1)/2)*1.2,32,a,L,3.0,(PALG,JADE,LIME)[i%3],3+(a>1.57)*.6,1+i*.2)
    for i,(dx,t) in enumerate(((-4,7),(1,3),(5,9))[:max(1,n//3)]): p.stem(13+dx*.4,31,13+dx,t+6,PALY,4,1,z=3);p.st(13+dx,t+4,['.o.','obo','lbd','lbd','lbd','lbd','obo','.o.'],{k:ramp(v)[0] for k,v in dict(o='3c1c14',b='7c4424',l='b0703c',d='5c3020').items()},4)
    return p.done(.6)
def lotus(fl):
    p=PX(20,17);c=FC[fl];pal=np.array([c['a'],c['b'],c['c'],c['c'],c['d'],c['d'],[255,250,245]])
    for q,L in ((2.9,7),(.24,7),(2.45,8),(.69,8),(2.0,8),(1.14,8),(1.57,9)): p.leaf(10,13,q,L,4.4,pal,3+(np.cos(q)<0)*.5-.3,0)
    for i in (-1,0,1): p.dot(10+i,10,ramp('ffc42e')[0],4)
    return p.out()[0]
sv=lambda n,a:(lambda im:im.crop(im.getbbox()).save('two/'+n+'.png'))(a if isinstance(a,Image.Image) else Image.fromarray(a))
for i,(n,s) in enumerate(((8,1),(5,2),(7,3))): sv(f'g_reed{i}',reed(n,s)[0])
for i,f in enumerate(('pink','white')): sv(f'g_lotus{i}',np.repeat(np.repeat(lotus(f),2,0),2,1))
sv('g_wfern0',im_(fern(FERN,17,4,26,48,7,3,8)));sv('g_wfern1',im_(fern(JADE,14,4,22,42,7,5,7)))
sv('p_fern1',im_(fern(FERN)));sv('p_fern2',im_(birdsnest()));sv('p_fern3',im_(fern(JADE,14,4,22,42,7,5,7)));sv('p_fern4',im_(fern(FERN,17,4,26,48,7,3,8)));sv('p_fern5',im_(fern(PALG,13,4,20,40,7,8,6)))
