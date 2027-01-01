// ---------- Banana Creek 2: the marks you earn. Every number can really be reached in this game, and the last one is about the people ----------
{
  ACH.length = 0; const T2 = () => S.two || {}, n = (id, name, d, fn, need, p = 2) => ACH.push({ id, n: name, d, fn, need, p }), kinds = c => Object.values(ITEMS).filter(i => i.cat === c && !i.modded).length, own = k => Object.keys(k || {}).length;
  lad('Earner', 'Earn # coins in total', () => S.stats.earned || 0, [10000, 100000, 1e6, 5e6], ['Pocket Money', 'Comfortable', 'The Shops Know You', 'The Bank Sends a Card']);
  lad('Collector', 'Find # different things', () => Object.keys(S.found).filter(i => ITEMS[i]).length, [50, 150, 300, 500, 700], ['Curious', 'Pockets Full', 'A Second Chest', 'A Third Chest', 'Where Does It All Go']);
  lad('Harvester', 'Harvest # crops', () => S.stats.harvest || 0, [50, 500, 2500, 10000], ['Dirty Knees', 'Green Thumb', 'Both Thumbs', 'The Soil Says Hello']);
  lad('Angler', 'Catch # fish', () => S.stats.fish || 0, [10, 100, 500, 1500], ['A Bite', 'Patience', 'Wet Sleeves', 'They Talk About You Down There']);
  lad('Species', 'Catch # kinds of fish', () => cnt('fish'), [10, 25, 40, kinds('fish')], ['Small Fry', 'Fish Friend', 'Bala Nods', 'Everybody in the Water']);
  lad('Legends', 'Catch # legendary fish', () => Object.keys(FISH).filter(f => FISH[f].legend && has(f)).length, [1, 3, Object.keys(FISH).filter(f => FISH[f].legend).length], ['This Big', 'Nobody Believes You', 'Now They Do']);
  lad('Bugs', 'Catch # kinds of bugs', () => cnt('bug'), [5, 15, kinds('bug')], ['Net Gain', 'Something in Your Hair', 'Hana\'s Equal']);
  lad('Slayer', 'Beat # monsters', () => S.stats.kills || 0, [25, 250, 1000], ['Shoo', 'Get Out of My Cave', 'They Turn Around Now']);
  lad('Depth', 'Reach floor # of the caves', () => S.deep.caves, [10, 25, 50, 75, 100], ['Cave Curious', 'The Crab Was Home', 'Half of Nowhere', 'No Daylight Left', 'Nothing Left Below']);
  lad('Chef', 'Cook # different dishes', () => S.cooked.length, [5, 20, 45, Object.keys(DISHES).length], ['Boiled an Egg', 'Somebody Asked for More', 'Ravi Takes Notes', 'The Long Menu']);
  lad('Crafter', 'Craft # different things', () => S.crafted.length, [5, 20, 45, Object.keys(CRAFTS).length], ['Two Left Hands', 'One Left Hand', 'Good Hands', 'Miles Is Worried']);
  lad('Artisan Maker', 'Make # different workshop goods', () => Object.keys(S.made || {}).length, [10, 40, 70, new Set(CHAINS.map(c => c.out)).size], ['First Workshop', 'Sawdust Everywhere', 'Master Maker', 'The Whole Chain']);
  lad('Digger', 'Dig up # treasures', () => S.stats.treasure || 0, [1, 10, 50], ['X Marks', 'Map Reader', 'More Holes Than Farm']);
  lad('Curator', 'Give # finds to the museum', () => S.museum.length, [10, 40, 80, MUSN], ['A Lonely Shelf', 'Nora Dusts Twice', 'People Ask for Directions', 'No Empty Hook']);
  lad('Friend', 'Reach 8 hearts with # people', () => heartsN(8), [1, 5, 12, 20, 28], ['A Friend', 'A Full Table', 'Two Full Tables', 'Everybody Knows Your Name', 'They Save You a Chair']);
  lad('Helper', 'Hear # stories to the end', () => Object.values(S.favs).filter(v => v === 2).length, [3, 10, 20, 28], ['You Asked', 'You Stayed', 'You Came Back', 'There When It Mattered']);
  lad('Errands', 'Finish # favours for people', () => S.stats.asks || 0, [5, 30, 120], ['Good Neighbour', 'Everybody\'s Legs', 'The Village Runs on You']);
  lad('Requests', 'Finish # notes from the board', () => S.stats.board || 0, [5, 25, 100], ['You Can Read', 'The Board Is Empty', 'A New Board, Please']);
  lad('Rancher', 'Own # animals', () => animalsAll().length, [2, 10, 24], ['A Pair', 'Loud Mornings', 'They Outnumber You']);
  lad('Orchard', 'Grow # fruit trees', () => Object.values(S.maps.farm.objs).filter(o => o.t === 'ftree').length, [3, 8, 20], ['Some Shade', 'One of Each', 'A Small Forest']);
  lad('Roads', 'Open # closed roads', () => S.stats.roads || 0, [1, 3], ['A Way Through', 'Nowhere Is Far']);
  lad('Decor', 'Reach # home comfort', () => comfort(), [10, 50, 150], ['Cosy', 'Very Cosy', 'Nobody Wants to Leave']);
  lad('Shipper', 'Sell # different things', () => Object.keys(S.shipped).length, [30, 120, 300], ['Open for Business', 'Something for Everybody', 'What Do You Not Sell']);
  lad('Years', 'Live # days in the village', () => S.days, [7, 28, 112, 224, 336], ['One Week', 'One Season', 'One Year', 'Two Years', 'Three Years, and Counting']);
  lad('Tides', 'Open # Tide Calendar gifts', () => S.tide.n, [7, 30, 100, 200, 365], ['Week of Tides', 'Month of Tides', 'Hundred Tides', 'Two Hundred Tides', 'A Real Year of Tides']);
  lad('Fest', 'Go to # different festivals', () => own(T2().fest), [1, 5, FESTS.length], ['You Came', 'You Danced a Bit', 'First to Come, Last to Leave']);
  for (const [a, b] of [['Reach 8 hearts with 1 people', 'Reach 8 hearts with one person'], ['Dig up 1 treasures', 'Dig up a treasure'], ['Open 1 closed roads', 'Open a closed road'], ['Go to 1 different festivals', 'Go to a festival']]) { const q = ACH.find(x => x.d === a); if (q) q.d = b; }
  n('two_bala', 'Two Captains', 'Row out to the boat house with Captain Bala', () => T2().bala >= 2 ? 1 : 0, 1);
  n('two_gus', 'What the Mud Kept', 'Bring Gus what he was looking for', () => T2().gus >= 3 ? 1 : 0, 1);
  n('two_bakers', 'Two Cups on the Table', 'Bring Nell and Otto back to the same kitchen', () => T2().bakers ? 1 : 0, 1);
  n('two_donkey', 'Paid in Carrots', 'Do the donkey\'s round on his night off', () => T2().donkey || 0, 1);
  n('two_won', 'The People Decide', 'Win the vote', () => T2().won ? 1 : 0, 1, 5);
  n('two_wed', 'Two Names on the Door', 'Get married', () => S.spouse ? 1 : 0, 1);
}
if (ITEMS.monsoon_bow) ITEMS.monsoon_bow.n = 'Storm Bow';
// Gus, Otto and Nell do not ask for a favour: their long story is the favour. Without this their last scene never came, and the mark over their heads never went away
const bigFavours = () => { if (!S || !S.two) return; if (S.two.gus >= 3) S.favs.kasim = 2; if (S.two.bakers) S.favs.otto = S.favs.nell = 2; };
TWODAWN.push(bigFavours); { const plain = talkTo; talkTo = (...a) => { bigFavours(); return plain(...a); }; }
