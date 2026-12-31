// The twenty additions to the kitchen. Use the same pen and crockery as the other dishes.
Object.assign(DISHART, {
  tomato_soup(a) {
    bowlA(a, 'f5eee1', 'd73526', '559c86');
    a.c(11, 11, 4, -2, 3, 'ffdab2', 1, 1.5);
    herbB(a, 16, 10);
  },
  rain_fritters(a) {
    leafA(a);
    for (const [x,y] of [[8,11],[15,9],[12,16],[18,14]]) {
      a.e(x,y,3,2.5,'e39833').d(x-1,y-1,'fff1a5',1.5).d(x+1,y,'aa5317');
    }
    a.l(4,4,3,6,'a2ecff').l(11,2,10,4,'a2ecff');
  },
  hibiscus_cooler(a) {
    cupA(a,'tall','d72a61','ffaacb');
    a.l(14,8,18,1,'faf7d0',1.6);
    for (const [x,y] of [[4,7],[7,4],[10,7],[7,10]]) a.e(x,y,2,2,'ef4577');
    a.d(7,7,'ffdf43',2);
  },
  bubur_lambuk(a) {
    potA(a,'f6daad');
    riceB(a,11,10,5,'f2dfbf');
    herbB(a,8,10);
    a.l(14,10,21,2,'9f592c',2).d(11,10,'ae4118',2);
  },
  lucky_pan(a) {
    a.l(13,13,22,4,'574960',4).e(10,15,9,6,'413648').o(10,14,8,4,'98613e');
    friedB(a,9,13,6);
    for(const [x,y] of [[3,6],[13,4],[20,17]]) a.l(x,y-2,x,y+2,'fdd544').l(x-1,y,x+1,y,'fff9a1');
  },
  eggplant_boats(a) {
    plateA(a,'cbe1df');
    for (const [x,y] of [[3,12],[8,17]]) {
      a.p([x,y,x+11,y-6,x+13,y-3,x+9,y+2,x+3,y+3],'61326d');
      a.l(x+2,y,x+11,y-4,'ffc763',3).d(x+7,y-2,'da3c26',2);
      herbB(a,x+2,y);
    }
  },
  corn_chowder(a) {
    cupA(a,'mug','f9bf32');
    for(const [x,y] of [[8,7],[11,5],[14,7]]) cubeB(a,x,y,1.6,'ffcd36');
    a.l(6,14,17,14,'3f82a4',2).l(7,18,16,18,'5ab7b7');
  },
  fried_stars(a) {
    boardA(a,'815135');
    for(const [x,y] of [[7,10],[17,8],[13,16]]) {
      a.p([x,y-5,x+2,y-2,x+5,y-2,x+3,y+1,x+3,y+4,x,y+2,x-4,y+4,x-3,y,x-5,y-2,x-2,y-2],'ffbd22');
      a.d(x-1,y-1,'fff5a2',2);
    }
  },
  salmon_on_a_plank(a) {
    boardA(a);
    a.p([2,14,7,7,20,6,17,15,10,18],'ec805a');
    for(let x=6;x<17;x+=4) a.l(x,10,x+2,15,'ffdabb',1.5);
    a.l(3,16,10,18,'573e55',2);
    herbB(a,18,11);
  },
  king_crab_boil(a) {
    potA(a,'f69433');
    crabB(a,12,9,'ef4025');
    a.l(5,18,19,18,'ffb04c');
  },
  grape_bread(a) {
    a.e(12,13,10,8,'ba6e31').e(8,15,6,7,'ffdc94');
    for(const [x,y] of [[5,14],[9,11],[10,17],[7,19],[15,9],[18,14]]) a.e(x,y,1.5,1.6,'6b3663');
    a.l(12,6,15,10,'ffeab1',2).l(17,7,19,10,'ffd177');
  },
  bahulu(a) {
    a.o(12,17,11,5,'a05f3c');
    for(const [x,y] of [[8,9],[17,12],[9,17]]) {
      for(const [u,v] of [[0,-3],[3,-1],[2,2],[-2,2],[-3,-1]]) a.e(x+u,y+v,2,2,'e79432');
      a.e(x,y,2.6,2.2,'ffd578');
    }
  },
  pumpkin_pie(a) {
    wedgeB(a,'db7029','a75429','ffae37');
    a.e(14,9,4,2.5,'fff1ce').e(15,7,2,2,'fffbeb').d(16,5,'ffffed');
    a.l(5,19,18,14,'ffbf61');
  },
  carrot_cake(a) {
    cakeB(a,['bd682b','ffeccf','cc7432'],'fff8dc');
    a.p([7,8,15,4,16,7],'ff7d1e');
    herbB(a,16,6);
    for(const x of [6,10,15,18]) a.d(x,x%2?18:11,'864124',1.6);
  },
  fig_and_cheese(a) {
    boardA(a,'94633c');
    a.p([3,14,12,6,18,10,18,16,3,18],'ffe8a0').l(3,14,18,10,'fff8cf',2);
    for(const [x,y] of [[8,11],[17,16]]) a.e(x,y,3.5,4.5,'6d3971').o(x,y,2.5,3,'f89391').d(x,y,'ffedba');
  },
  watermelon_ice(a) {
    stickB(a,12,14,12,22);
    a.p([4,16,11,2,13,2,20,16],'f84452').l(4,16,20,16,'fff9b2',2).l(4,18,20,18,'4ab25c',2);
    for(const [x,y] of [[12,7],[9,12],[15,12]]) a.l(x,y,x,y+1,'482335');
  },
  cloud_floss(a) {
    stickB(a,12,12,15,23);
    for(const [x,y,r,c] of [[11,12,6,'bb8ed9'],[16,9,5,'f7a9d8'],[7,9,5,'f9b9e3'],[11,6,5,'ffd3ef']]) a.e(x,y,r,r,c);
    a.c(10,8,4,3,5,'fff0ff',2);
  },
  storm_pudding(a) {
    a.o(12,19,11,3,'d7deef').p([4,18,7,5,17,5,20,18,13,20],'60418d').e(12,6,5,2,'ad82de');
    a.p([13,6,8,13,12,13,10,18,17,10,13,10,16,6],'ffdf48');
  },
  snow_lotus_tea(a) {
    cupA(a,'tea','62b6ca');
    for(const [x,y] of [[5,6],[8,4],[12,2],[16,4],[19,6]]) a.l(12,10,x,y,'e0c0ff',3).l(12,9,x,y,'fffaff');
    a.d(12,8,'ffd453',2);
  },
  feast_of_banana_creek(a) {
    leafA(a,'36834b');
    riceB(a,12,10,6);
    prawnB(a,6,13,3);
    eggB(a,17,10);
    fishB(a,13,17,8,'e48039');
    herbB(a,10,8);
  },
});
