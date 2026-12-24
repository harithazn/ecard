// The app icon, painted from the game's own pictures: node apps/icon/make-icon.js (needs a fresh dist/index.html)
const { open } = require('../../tools/lab'), fs = require('fs'), path = require('path');
(async () => {
  const g = await open({ seed: 3 }); await g.fresh();
  const out = await g.E(`(()=>{
    const N=54,mkc=()=>mk(N,N),B=mkc(),b=B.getContext('2d'),box=(x,y,w,h,c)=>{b.fillStyle=c;b.fillRect(x,y,w,h)};
    [['#2f7fd0',0,9],['#4a9fe0',9,8],['#74bdec',17,7],['#a8dcf4',24,6],['#d8f2f4',30,4]].forEach(([c,y,h])=>box(0,y,N,h,c));
    for(let y=0;y<34;y++)for(let x=(y&1);x<N;x+=2)if([8,16,23,29].includes(y))box(x,y,1,1,{8:'#4a9fe0',16:'#74bdec',23:'#a8dcf4',29:'#d8f2f4'}[y]);
    const sun=['..####..','.######.','########','########','########','########','.######.','..####..'];sun.forEach((r,j)=>{for(let i=0;i<8;i++)if(r[i]==='#')box(31+i*2,6+j*2,2,2,j<3?'#fff6c8':'#ffe27a')});
    box(0,34,N,20,'#1f8ab8');box(0,34,N,2,'#6ad0e0');box(0,40,N,4,'#2aa0c4');for(let i=0;i<16;i++)box((i*17)%N,36+(i*7)%17,3+(i%3),1,'#a8ecf0');
    box(0,46,N,8,'#e8c878');box(0,45,N,1,'#fff0c0');for(let i=0;i<14;i++)box((i*13)%N,47+(i*5)%6,2,1,'#c89a50');
    const F=mkc(),f=F.getContext('2d'),ic=icon('banana');f.imageSmoothingEnabled=false;window.IC=[ic.width,ic.height];const k=1;f.drawImage(ic,Math.round((N-ic.width)/2),Math.round((N-ic.height)/2)+1);
    return{bg:B.toDataURL(),fg:F.toDataURL(),s:[ic.width,ic.height],names:Object.keys(CROPS).filter(k=>/banana/.test(k))}})()`);
  console.log(out.s, out.names, g.errs); for (const k of ['bg', 'fg']) fs.writeFileSync(path.join(__dirname, k + '.png'), Buffer.from(out[k].split(',')[1], 'base64')); await g.close();
})();
