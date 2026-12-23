// Where things may stand: the rules, the basement and Grandfather's cellar, played in the real game. node tools/spots-check.js [p for a phone]
const {open}=require('./lab'),bad=[];const ph=process.argv[2]==='p';(async()=>{
const L=await open(ph?{seed:3,w:844,h:390,touch:1}:{seed:3,w:1280,h:720}),{p,E}=L;await L.fresh();
const w=t=>p.waitForTimeout(t),out=[];const ok=(m,c)=>{ console.log(c ? 'ok  ' : 'FAIL', m); if (!c) bad.push(m); };
const go=(id,x,y,d=0)=>E(`closeUI(1);enterMap('${id}',${x},${y},${d});0`).then(()=>w(300));
const tryIt=(id,item,x,y)=>E(`(()=>{enterMap('${id}',${x},${y}-1,0);const z=objs();delete z[K(${x},${y})];S.inv[0]={id:'${item}',n:1,q:0};S.sel=0;placeItem(${x},${y});const r=(objs()[K(${x},${y})]||{}).id==='${item}';return r})()`);
await E(`S.time=700;getHouse();0`);
await go('house',5,8);
ok('hatch label',await E(`(P.x=1*T+8,P.y=7*T+12,P.dir=0,interactInfo().label)`)==='Go down');
await E(`interactInfo().fn();0`);await w(1500);ok('in basement',await E(`MAP.id`)==='in:house:base');
ok('up label',await E(`(P.dir=3,interactInfo()&&interactInfo().label)`)==='Go up');
const B='in:house:base',C='in:farm:cellar';
ok('furnace house no',!await tryIt('house','clay_furnace',5,7));ok('furnace base no',!await tryIt(B,'clay_furnace',5,7));ok('furnace farm yes',await E(`(()=>{enterMap('farm',30,24,0);for(let y=22;y<30;y++)for(let x=20;x<40;x++){delete objs()[K(x,y)]}return 1})()`)&&await tryIt('farm','clay_furnace',30,25));
for(const i of ['ageing_cask','ferment_barrel','cheese_churn','bean_vat']){ok(i+' house no',!await tryIt('house',i,5,7));ok(i+' farm no',!await tryIt('farm',i,31,26));ok(i+' base',await tryIt(B,i,5+['ageing_cask','ferment_barrel','cheese_churn','bean_vat'].indexOf(i),6));}
ok('cask old cellar',await tryIt(C,'ageing_cask',9,7));
ok('loom house',await tryIt('house','loom',7,7));ok('sprinkler house no',!await tryIt('house','simple_sprinkler',6,7));ok('door blocked',!await tryIt(B,'storage_chest',2,4));
ok('chair village no',!await tryIt('village','chair',30,30));ok('chair farm',await tryIt('farm','chair',33,25));ok('chair base',await tryIt(B,'chair',9,7));
// machine keeps through night + save
await go(B,4,7);await E(`S.maps['${B}'].objs[K(5,6)].job={out:'curd',n:1,end:abs()+60};S.maps['${B}'].objs[K(6,6)].job={out:'curd',n:1,end:abs()+6000};P.x=5*T+8;P.y=7*T+12;P.dir=3;0`);await w(600);
await E(`newDay(1);0`);ok('still there',await E(`Object.values(S.maps['${B}'].objs).filter(o=>o.t==='p').length`)===5);
await go(B,5,7,3);ok('collect',await E(`(()=>{P.x=5*T+8;P.y=7*T+12;P.dir=3;const i=interactInfo();return i&&i.label})()`)==='Collect');
ok('axe lifts',await E(`(()=>{const o=objs()[K(7,6)];hitObj(7,6,'axe',1);return !objs()[K(7,6)]&&drops.length>0})()`));
await go('house',5,7);await go(C,7,8,3);await w(300);ok('cellar kept',await E(`(objs()[K(9,7)]||{}).id`)==='ageing_cask');
ok('save trip',await E(`(()=>{const t=JSON.parse(JSON.stringify(S));return !!t.maps['${B}'].objs[K(8,6)]})()`));
await go('house',5,7);await E(`S.houseLv=4;getHouse();enterMap('house',12,10,0);0`);await w(500);await E(`(P.x=1*T+8,P.y=(MAP.h-3)*T+12,P.dir=0,interactInfo().fn(),0)`);await w(1500);
ok('every catalogue piece says where and what', await E(`Object.keys(WARES).every(i=>/house/.test(wareNote(i))&&/You can|Decoration/.test(wareNote(i)))`));ok('every placeable says where', await E(`Object.values(ITEMS).filter(i=>i.place&&!i.fix).every(i=>/Place it/.test(i.d))`));
await E(`S.gold=1e6;openCatalogue('jaya','Lights');0`);await w(400);
await E(`S.fur={'chair/0':1,'floorlamp/2':1,'picture1/1':2,'vase/0':1,'table/1':1,'piano/1':1};openHome();0`);await w(400);
await E(`closeUI(1);openBarber('home');0`);await w(500);await E(`lookTab='hair';closeUI(1);openBarber('home');0`);await w(500);
ok('no page errors', !L.errs.length); await L.close(); if (bad.length) process.exitCode = 1})()
