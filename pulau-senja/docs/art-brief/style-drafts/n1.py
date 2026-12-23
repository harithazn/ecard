# buildings after dark: most windows lit, doors glowing
import cb,f2,r1,random
from kit import P
W,D,GL=cb.B.win,cb.B.door,cb.B.glass
def night(fn):
    def win(s,x,y,w=9,h=11,f='teak',lit=0,box=None,arch=0):return W(s,x,y,w,h,f,1 if lit or (x*7+y*13)%10<7 else 0,box,arch)
    def door(s,x,y,w,r='teak',two=0,lit=0):return D(s,x,y,w,r,two,1)
    def glass(s,x,y,b,e,r='lagoon',t=1,sx=6,sy=6,lit=5,seed=1):return GL(s,x,y,b,e,r,t,sx,sy,max(lit,45),seed)
    cb.B.win,cb.B.door,cb.B.glass=win,door,glass
    try:return fn()
    finally:cb.B.win,cb.B.door,cb.B.glass=W,D,GL
def day_night(i):
    if i=='y063':return r1.depot(0),r1.depot(1)
    if i=='y077':return r1.towers(0),r1.towers(1)
    return f2.C[i](),night(f2.C[i])
if __name__=='__main__':
    import json
    from PIL import Image
    K=json.load(open('/home/user/ecard/pulau-senja/docs/art-brief/art-picks.json'));I=[i for g in('city-1','city-2','city-3') for i,v in K[g]['picks'].items() if v=='n']+['y063','y077'];I.sort();L=[]
    for i in I:L.append(day_night(i))
    n=sum(1 for a,b in L if a.tobytes()==b.tobytes());print(len(I),'same day and night:',[i for i,(a,b) in zip(I,L) if a.tobytes()==b.tobytes()])
    S=Image.new('RGB',(14*138,-(-len(L)//14)*262),(40,40,70))
    for q,(a,b) in enumerate(L):S.paste(b,(q%14*138,q//14*262+260-b.height),b)
    S.save('n17.png');print(S.size)
