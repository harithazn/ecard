# the animals that were still missing, drawn the same way
import beast as Bt
QUAIL=['..tt..........','...t..........','..bbbb........','.ewKbb........','.eewwbd..ddd..','..gwwbbbbbsbd.','..gggbsbbsbbdd','..ggggbbsbbbd.','...gggggbbdd..','....gggddd....']
PEA=['..t.t.........................','...t..........................','..cccc........................','.eKwcc......................gg','.eewccc..................ggggo','....ccc..............ggggogggg','....cccc........gggggoggggoggg','....ccccccccgggggogggggoggggg.','....cccccccggggoggggogggggg...','.....cccccccggggggggggggg.....','......ccccccddgggggggg........','........ccddd.................']
RABBIT=['...ww..ww.....','...wp..wp.....','...wp..wp.....','...ww.ww......','..wwwwww......','.wwKwwww......','.nwwwwwwwww...','.wwwwwwwwwwww.','..dwwwwwwwwwww','...wwwwdwwwwww','...wwwwwdwwwwd','....wwwdwwwdd.']
SHEEP=['......wwww....................','....wwwwwww...................','...wwwwwwww....wwwwww.........','..eeffffwww..wwwwwwwwwww......','.eeffffffwwwwwwwwwwwwwwwww....','...fKfffffwwwwwwdwwwwwwwwww...','...ffffffwwwwdwwwwwwwdwwwwww..','...fffffwwwwwwwwwwwwwwwwwwww..','...nfffwwwwwwwwwdwwwwwwwwdww..','....ff..wwwwwwwwwwwwdwwwwwwd..','........wwwdwwwwwwwwwwwwwwdd..','.........wwwwwwdwwwwwwwwwdd...','..........ddwwwwwwwwwdddd.....']
DOG=['...oo...oo...............o..','..ooo..ooo..............oo..','..ooooooooo............oo...','..eoooooooo...........oo....','..eoKoooooo..........ooo....','.wwwwoooooossssoooossoo.....','nwwwwwooooosssssooossss.....','.wwwwwooooooooooooooooo.....','...wwwrroooooooooooooos.....','....wwyrwwoooooooooooos.....','.....wwwwwooooooooooooo.....','......wwwwwwwoooowwwoo......']
DONKEY=['..oo...oo.....................','..opo..opo....................','..opo..opo....................','..opo..opo....................','...ooooooo....................','...oooooooo..mmm..............','...oKoooooo.mmoooooooooooo....','..oooooooooommooooooooooooot..','.wwwwooooooomooooooomoooooooT.','.wnwwwooooooooooooooooooooooT.','.wwwwwo..oooooooooooooooooodT.','..www....oooooooooooooooooodB.','..........oooooowwwwwwoooood..','..........ddooowwwwwwwooodd...']
WORM=['....................','...www..www..www....','..wwwwwwwwwwwwwwww..','.wKwwwdwwwdwwwdwwww.','.wwwwwwdwwwdwwwdwww.','..dwdwddwddwdddwdd..']
MONK=['.....oooo.................','....oooooo............oo..','...effffoo..........oo..o.','..ffffffooe........oo.....','..fKffKfooe........oo.....','..ffffffoo.........oo.....','...fnnfooooooooo..oo......','....ffooooooooooooo.......','.....wwooooooooooo........','.....wwwoooooooooo........','.....wwwoooooooooo........','......wwwoooooooo.........']
def add(n,rows,pal,legs,L,a,b): Bt.A[n]=(rows,pal,legs,L,a,b)
add('quail',QUAIL,dict(b='a8784c',d='70482c',s='e8c898',g='f0dcb4',w='fff0d8',t='4c2c20',e='c89048',K='2c1820'),[(5,1),(8,0)],2,'e','e')
add('peafowl',PEA,dict(c='2c74c8',d='1c4c8c',g='3ca868',o='f0c43c',t='2c74c8',w='f4f0e8',e='c8a060',K='181420'),[(7,1),(10,0)],3,'e','e')
add('rabbit',RABBIT,dict(w='f8f0ec',d='d4c0bc',p='ffacb0',n='f08890',K='3c1c24'),[(4,1),(6,0),(10,1),(11,0)],1,'w','d')
add('sheep',SHEEP,dict(w='fff8ec',d='dcccc4',f='6c5450',e='58403c',n='a87c74',K='f8f0e0'),[(11,1),(13,0),(20,1),(22,0)],4,'f','k')
add('dog',DOG,dict(o='d89044',s='a86428',w='fff4e0',e='8c4c24',n='3c2020',r='e84038',y='ffd040',K='2c1820'),[(7,1),(10,0),(18,1),(20,0)],4,'o','w')
add('spotdog',DOG,dict(o='f4ece4',s='7c5038',w='fffaf4',e='7c5038',n='3c2020',r='3890d0',y='ffd040',K='2c1820'),[(7,1),(10,0),(18,1),(20,0)],4,'o','w')
add('donkey',DONKEY,dict(o='a0949c',d='74687c',p='e0a8a4',m='4c4050',w='f0e8e0',n='5c4850',t='4c4050',T='74687c',B='3c3040',K='201420'),[(11,1),(13,0),(23,1),(25,0)],5,'o','k')
add('silkworm',WORM,dict(w='fff8e4',d='d8ccac',K='3c2c24'),[(4,1),(8,0),(12,1),(16,0)],1,'d','d')
add('monkey',MONK,dict(o='8c5838',w='d8a878',f='f0c898',e='d89c78',n='a86048',K='2c1820'),[(6,1),(8,0),(14,1),(15,0)],3,'o','f')
for n,o,s,w in (('greycat','a0a0b4','70708c','f4f0f4'),('blackcat','50485c','383044','8c8498')): add(n,Bt.CAT,dict(o=o,s=s,w=w,p='ff9c9c',K='f0d040' if n=='blackcat' else '2c1820',h='ffffff'),[(5,1),(9,0),(18,1),(22,0)],4,'o','w')
if __name__=='__main__':
    import sys;from PIL import Image;im=Image.new('RGB',(1100,330),(88,140,70));x=y=4
    for k in ('quail','peafowl','rabbit','sheep','dog','spotdog','donkey','silkworm','monkey','greycat','blackcat','cat','catsit','catnap'):
        a,w=Bt.sheet(k);a=Image.fromarray(a[:,:w*3]);
        if x+a.width>1096: x=4;y+=80
        im.paste(a,(x,y),a);x+=a.width+10
    im.save(sys.argv[1])
