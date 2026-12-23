import sys;src=open('pic.py').read();exec(src[:src.index("rows=[(")])
import a3
S=Image.new('RGBA',(1500,300),(110,176,70,255))
for k in range(4):S.alpha_composite(a3.goat(k).resize((336,280),0),(10+k*290,10))
c=X('animal','cow','walk_side',48).resize((336,280),0);S.alpha_composite(c,(1160,10))
S.convert('RGB').save('brown-goat.png')
c=Image.open('scene2.png').crop((330,390,1000,630)).resize((1340,480),0);c.save('brown-goat-on-farm.png')
