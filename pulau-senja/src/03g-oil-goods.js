// ---------- what the well gives. Four goods, and each one opens a door that nothing else in the game opens ----------
[['Fuel Drum', 340, ['drumcan', 'c83a2a', 'f4c84a'], 'Boats drink it, drills drink it, and builders who work through the night drink it too. In a manner of speaking.'],
  ['Plastic Pellets', 300, ['pellets', '8ad0e0', 'fff4dc'], 'Pipes, cable, and the windows of diving hoods. Made to last, so make only what should.'],
  ['Asphalt', 320, ['tarpot', '3a3a44', '6a6a78'], 'Black, hot and patient. Nothing wild pushes up through it.'],
  ['Paraffin Wax', 310, ['waxblock', 'fff4dc', 'e8c890'], 'It keeps air out and flavour in, and a floor shining for years.'],
].forEach(([n, p, art, d]) => { item(n, 'material', p, art, d, { clean: 1, src: 'The stills beside the New Sundown well' }); });
rows(`
Outboard Motor|g_motor|c83a2a|c0c8d0|engine*1,steel_bar*4,hardwood_beam*2|fishing:10|gadget|Hang it on any boat, at any water, in any weather, and go to any dock you know. Drinks one Fuel Drum a trip.
Diving Hood|g_hood|d8a030|8ad0e0|glass_pane*4,plastic_pellets*8,copper_wire*6|fishing:9|gadget|Walk on the sea bed for an hour, once a day, and bring up what lies there. Every coast keeps something different.
Export Seal|g_seal|c83a5a|fff4dc|paraffin_wax*1,paper*2|farming:8|gadget|Seals tonight's shipping crate for a far port, where nobody has too much of anything. Your goods cannot crowd their own price.
Asphalt Road|path|44444e|6a6a78|asphalt*1,stone*6|foraging:6|path|No weed, stone or seedling will ever settle within two tiles of it.
`).forEach(defCraft);
