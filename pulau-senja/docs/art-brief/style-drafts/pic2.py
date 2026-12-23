import sys
src=open('pic.py').read()
i=src.index("rows=[(");j=src.index("# scene: codex");
exec(src[:i]);import a2,a3
X_=lambda i:X('fruit_tree',i,'fruiting',72)
S=Image.new('RGBA',(1500,1000),(246,238,216,255));d=ImageDraw.Draw(S)
C=[('My first try',a2.jackfruit(),a2.rambutan()),('My second try',a3.jackfruit(),a3.rambutan()),('Codex (mango, durian)',X_('mango'),X_('durian'))]
for k,(n,p,q) in enumerate(C):
    x=12+k*496;d.text((x+2,8),n,font=F(21),fill=ink);d.rectangle((x,40,x+484,350),fill=(110,176,70),outline=(40,125,55) if k==1 else None,width=5)
    for c,im in enumerate((p,q)):im=im.resize((im.width*3,im.height*3),0);S.alpha_composite(im,(x+14+c*236,60))
d.text((14,366),'Goat: my first try, then my second try walking',font=F(21),fill=ink);d.rectangle((12,398,1488,570),fill=(110,176,70))
for k,im in enumerate([a2.goat(0)]+[a3.goat(n) for n in range(4)]):im=im.resize((192,160),0);S.alpha_composite(im,(40+k*290,402))
S.crop((0,0,1500,582)).convert('RGB').save('try2.png')
