// ---------- Banana Creek 2: what everybody says at the festivals ----------
// One block for each person. w: wet, and a friend. d: wet, and not a friend yet. i: the ice cream that is right for them ; the ones that are nearly right. y: the right one. n: the wrong one. z: asleep
const FESTSAY = {}; { let cur = null; for (const raw of `
harun
w He takes it full in the chest and does not move. "At your age," says Elder Henry, wiping his glasses, "I would have had you in the creek by now. Give me a moment. I am still planning it."
d "I see," says Elder Henry. Water runs out of his sleeve for quite a long time. "I had wondered what the ministry would send us."
i ginger ; honey , vanilla
y He eats all of it without a word, and then he folds the paper and puts it in his pocket. "My mother made this," says Elder Henry. "On the one hot day a year. I had forgotten that there was a taste to go with it."
n "Very modern," says Elder Henry. He finishes it, because he was raised to. It takes him eleven minutes.
z "The stool... goes to the shovel one..."
siti
w Auntie Rosie puts her hands on her hips. Then she takes a full watering can from under her own counter. She had it ready. "I raised FIVE," she says.
d "I ironed this," says Auntie Rosie. That is all she says. It is enough.
i strawberry ; lemon , mango
y Auntie Rosie closes her eyes. "Who told you?" she says. "Nobody told you. Nobody knows. My husband knew." Then she says it is dripping, and you had better come closer and take a bite before it goes on the floor.
n "It is cold," says Auntie Rosie. "I will say that for it. It is certainly cold."
z "...not those. Those are last year's. Do not tell Benny..."
jaya
w Miles looks at his shirt. "Good pressure," he says. "Who made the nozzle?" Then he picks up a bucket, and he has very big arms.
d "I had a pencil behind that ear," says Miles.
i roasted corn ; burnt sugar , vanilla
y Miles laughs so loudly that somebody drops something. "It tastes like lunch on a roof," he says. "First job I ever had. My dad and me, and two cobs, and no ladder."
n "It is... yes," says Miles. "Somebody measured that wrong."
z "...measure twice... measure twice... now where is the wall..."
wan
w "OH!" says Granny Joy. And then: "Again. My back was hot."
d Granny Joy looks down at herself. "Well," she says. "That is the washing done."
i banana ; ginger , coconut
y Granny Joy holds your arm while she eats it, because she wants to sit down and she does not want to stop. "I used to make him one of these every Sunday," she says. She does not say who. She gives you the last bite.
n "Thank you, love," says Granny Joy. She gives it to Finn as soon as you look away. You had not looked away.
z "...three plates, Finn. Three. You never know..."
aiman
w Finn screams with happiness. He has been waiting for this since breakfast. He has also been hiding a much bigger water gun behind his back.
d Finn stares at you. His lip goes. Then he shoots you in the ear and runs.
i blue ; strawberry , banana
y "It is BLUE," says Finn. His mouth is blue. His ears are blue. "It does not taste of anything! It just tastes of BLUE! You are the best one!"
n "It is okay," says Finn, in the voice of somebody who is seven and has been let down by the world.
z "...no, YOU are the dog..."
bala
w Nothing happens in his face at all. "Dry season," says Captain Bala. He walks past you into the sea, up to his neck, and looks at you from there. It may be the best joke that he knows.
d "I have been wet," says Captain Bala, "for thirty-one years."
i sea salt ; coffee , burnt sugar
y He looks at it. He looks at you. "Hm," says Captain Bala. He turns away while he eats the rest, so that you will not see what his face is doing.
n "Fish would not take that," says Captain Bala. He eats it. "I have had worse. I cooked it myself."
z "...both hands on the rope, boy... both hands..."
budi
w Benny laughs until he has to hold on to Minister. Minister is also wet, and Minister is not laughing.
d "You got Minister," says Benny. "Say sorry. Not to me."
i plain milk ; cheese , vanilla
y "That is just milk," says Benny, with great respect. "That is just cold milk that somebody left alone." He holds it out to Minister. They finish it together.
n "Fancy," says Benny. He means it kindly. He puts it down where a hen can find it.
z "...Minister, that is my side of the bed..."
ravi
w "My SPICES," shouts Ravi, and holds his apron pockets shut with both hands, and then he sees your face and begins to laugh, and then he remembers that he knows where the cold tap is.
d "Do you know," says Ravi slowly, "what happens to saffron when it gets wet? No. You do not. Nobody who knew would have done that."
i vanilla ; chilli , cheese
y Ravi chews. "Real," he says. "Real vanilla. Black dots." He turns the cone round and round. "In the bank I had lunch at my desk for nine years. I could not tell you one single thing that I ate. Thank you. I will remember this one."
n "Interesting," says Ravi. You have cooked with him long enough to know what that word means.
z "...it needs salt. No. It needs less me..."
melur
w Jasmine blinks the water off her eyelashes. "The flowers needed it," she says. "I did not. But they are pleased with you."
d Jasmine looks at the water on her sleeve, and then at you, as if you were both a kind of greenfly.
i lavender ; honey , strawberry
y Jasmine smells it for a long time before she tastes it. "It smells of nothing to me," she says. "I have not smelled anything since I was nineteen. But I know exactly what this is." She smiles. "Now you know too. Do not tell the flowers."
n "It is a very nice colour," says Jasmine, which is what she says about weeds.
z "...the blue ones on the left... he liked the blue ones..."
rimba
w Old Moss turns his face up into it, like a plant. "More to the left," he says.
d Old Moss does not seem to notice. After a while he says: "Rain. Early."
i pine ; blueberry , green tea
y "Ah," says Old Moss. He eats the paper as well. "Somebody in the city has understood trees. Write down his name. He will be lonely."
n "This one died of sugar," says Old Moss, and buries it, not unkindly.
z "...a hundred and four... a hundred and five... hello, a hundred and six..."
mei
w There is a hiss. Mei Lin was still warm from the forge. She looks at the steam, and then at you, and one corner of her mouth goes up. "Quenching," she says. "Now I am harder. Run."
d "Iron rusts," says Mei Lin. She does not say anything else, and you find that you have taken a step back.
i chilli ; ginger , black sesame
y Mei Lin takes one bite, and stands still. "Hot AND cold," she says. "At the same time." She walks away with it. An hour later you hear hammering, and somebody is singing.
n "It is melting," says Mei Lin. "Everything melts. Most things melt better than this."
z "...not red yet... wait... wait... now..."
nurul
w Nora holds her notebook over her head, not herself. The notebook is dry. Nora is not. "Priorities!" she says, laughing.
d "Paper," says Nora. "I carry PAPER."
i black sesame ; coffee , lavender
y "It is the colour of ink," says Nora, delighted. Her teeth are grey. She does not know. She smiles at everybody all afternoon, and you decide not to tell her, because it is too good.
n "People ate worse in the sixteenth century," says Nora. She tells you what. Now neither of you is hungry.
z "...no, please, go on. What did the king say?..."
anjali
w "Thirty-one degrees in the shade," says Dr. Anjali, dripping. "Medically, that was correct." She takes your water gun out of your hand and shoots you, medically.
d Dr. Anjali wipes her glasses. "I have a needle," she says pleasantly, "in this bag. I only mention it."
i lemon ; ginger , green tea
y Her whole face pulls together, and then opens. "Sour," says Dr. Anjali. "Oh, that is a proper sour. Eleven years I have been telling people to eat something sour, and nobody ever once brought ME anything."
n "Do you know how much sugar," says Dr. Anjali, and then she sees your face, and eats it. "Delicious," she says. She is a very bad liar for a doctor.
z "...say aah... that is not your mouth, Benny..."
dewi
w Talia looks at the water running down her best cloth, and the colours running after it. "Purple into green," she says. "I have tried to get that for a YEAR. Do it again. Do it HERE."
d "This took me nine weeks," says Talia. She turns round so that you can see all nine of them, wet.
i purple yam ; blueberry , lavender
y Talia holds it against her sleeve. It is the same purple. She is so happy about it that it melts down her arm before she has eaten half. "Do not wipe it off," she says. "I want to see how it dries."
n "I would not wear it," says Talia.
z "...if the elephant is upside down nobody will notice..."
hana
w Something small flies out of Hana's hair. "Oh, THERE you are," she says to it. And to you: "Thank you. I have been looking for him since Tuesday."
d "There was a moth on that sleeve," says Hana quietly. "He was asleep."
i honey ; lavender , lemon
y Hana breaks off a corner of the cone and puts it on a stone. A bee comes. The two of them eat. "She says that it is from the lower meadow," says Hana. "She says that it is her cousin's."
n "The ants will be very glad," says Hana. She has already put it down for them.
z "...four hundred and twelve... no, you I have counted..."
suri
w Ada writes something down. The pencil does not work on wet paper. "Water is a good conductor," she tells you. "I am going to come back in a minute with a bigger question."
d "That was not a fair test," says Ada. "I was not told that there was a test."
i blueberry ; blue , lemon
y "This is a berry," says Ada, "that has been made into snow. That is not one thing. That is TWO THINGS." She does not talk for almost a minute, which has never happened before.
n "I would like to give it a three," says Ada. "Out of what? That is a good question. Out of a hundred."
z "...because the moon is LAZY, that is why..."
lani
w Lani holds up a jar and shakes the last drops into it. "That was a lovely one," she says. "It went 'fwip'. Yours is the first 'fwip' that I have."
d Lani does not say anything. She has very expressive eyebrows for somebody who only listens.
i mango ; coconut , banana
y Lani bites it, and listens. "It creaks!" she says. "Listen!" You put your ear next to her cone. It does creak, a little. You stand there for a while, the two of you, listening to an ice cream.
n "It does not make any sound at all," says Lani, disappointed.
z "...shh. That one is a B flat..."
rosnah
w Bonnie is covered in flour, and now Bonnie is covered in dough. She looks at her arms. "Well, do not just STAND there," she says, laughing. "Knead me."
d "There are forty tarts on that tray," says Bonnie. "There WERE forty tarts on that tray."
i butter biscuit ; vanilla , strawberry
y Bonnie's eyes fill up. "They put the biscuit IN it," she says. "Broken. Not crumbs. Broken by hand. Somebody stood there and broke it by hand." She has to sit down on a barrel.
n "It is very brave of them," says Bonnie, "to sell that."
z "...one more tray... then I will sleep..."
kasim
w Gus lifts the cat higher. The cat is dry. Gus is not. "Good," he says to the cat. "Good." And to you, after a while: "Nice aim."
d Eleven cats look at you. You had not known that it was possible to be disliked by eleven of anything.
i sardine ; plain milk , sea salt
y Gus tastes it. Then he sits down on the ground, and eleven cats come out of nowhere. "It is horrible," says Gus happily. "It is really horrible. They love it. Look at them. Nobody ever thinks of them."
n The cats smell it, and walk off with their tails up. "They have decided," says Gus. "I only live there."
z "...he only went out to post a letter..."
lampu
w "I thought it was the DARK," says Wick, holding his heart. "I thought it had got me in the DAY." Then he laughs, a bit too long, and shoots over his own shoulder in case there is something there.
d Wick shakes his matches. They make a sad little wet sound.
i burnt sugar ; honey , vanilla
y There is a hard brown top on it, and somebody has set it on fire for a second. Wick watches the small blue flame until it goes out. "It went out," he says, "and nothing happened. It was still nice underneath." He says it as if it was important. It is.
n "I like it," says Wick quickly. "I like it. Is it meant to be this shade? In the evening it will be quite dark."
z "...leave the small one on. Just the small one..."
tukang
w There is a bang, and a little smoke comes out of Old Cog's pocket. "Aha!" he says. "So THAT is what the red wire does. My dear friend, you have saved me a fortnight."
d "It was going to be a surprise," says Old Cog, looking at something in his hands that used to have a light on it.
i coffee ; chocolate , burnt sugar
y "It is awake!" says Old Cog. "It is an ice cream and it is AWAKE!" He eats three quarters and puts the rest in his pocket for later. You decide not to say anything. It is thirty degrees in that pocket.
n "The idea is sound," says Old Cog. "It is the ice cream that does not work."
z "...turn it the OTHER way, then it is a kettle..."
laut
w "High water," says Elder Marlin, looking at his shoes. "Ten past two. Hm. That is not in the table." He writes it into the table.
d Elder Marlin looks at the sky, and at the sea, and at you, and it is quite clear which of the three he understands least.
i coconut ; sea salt , mango
y Elder Marlin eats it the way that he does everything, slowly, and facing the water. "There was an old man on the point who sold these," he says. "He rowed over with a block of ice in a blanket. By the time he got here it was always half a block. We paid for a whole one."
n "The tide goes out as well," says Elder Marlin, handing it back to you politely. "Nobody minds."
z "...going out now... going out..."
tuah
w Old Arthur looks at the wet steps. He has been sweeping since six. "Dust," he says at last, "does not fly when it is wet." He puts the broom down. You have never seen him put the broom down.
d Old Arthur sweeps the water off the step. Then he sweeps next to your shoes. Then he sweeps your shoes.
i green tea ; ginger , lemon
y "Not sweet," says Old Arthur. It is the highest thing that he can say. He eats it standing, looking at a leaf that has just come down on his clean step. He lets it lie.
n Old Arthur bows, and eats it, and bows. He is so polite about it that you feel terrible.
z "...it will only blow back... good..."
teo
w The goose screams. Teo does not. "Wet goods," he says at once, "half price. Wet salesman, also half price. Name a number."
d "That will be forty coins," says Teo. "For the shirt. Fifty for the feelings. The goose is not for sale and has not forgiven you."
i chocolate ; coffee , mango
y "Do you know what I would charge for this?" says Teo with his mouth full. Then he looks at it. "No," he says. "I would not sell it. How strange. I would not sell it."
n Teo sells it to somebody else before it has melted. He gives you half of the money. You feel that this says something about him, and that it is good.
z "...and for you, madam... the same goose..."
kai
w "FINALLY," shouts Kai. "A WAVE!"
d "Not cool," says Kai. He thinks about it. "Well, yes. Cool. But not COOL."
i coconut ; mango , blue
y "Dude," says Kai. He cannot say anything else. "DUDE." He lies down on his back, right there, and eats it looking at the sky. "It tastes like not being anywhere else."
n "Huh," says Kai. "It is like when you wait an hour for the wave, and it is just water."
z "...paddle, paddle, paddle, paddle..."
barnaby
w Mayor Barnaby opens his mouth, and nothing comes out, and then he laughs, one short laugh, like somebody who has found a coin in an old coat. "Nobody saw that," he says.
d "This suit," says Mayor Barnaby, "is DRY CLEAN ONLY." You had not known that a person could say something in capital letters and also shiver.
i the expensive one ; chocolate , burnt sugar
y "Ah," says Mayor Barnaby. "There is gold on it. Real gold." He does not eat it at first. He walks around the square with it. When he thinks that nobody is looking he licks it, and you see that he is having a very nice time, and that he would be so much easier to like if he did this more.
n "Hm. Yes. Local," says Mayor Barnaby. He carries it about for a while, in case somebody wants to take a photograph.
z "...please clap..."
otto
w Otto laughs until he coughs. "Now I have had my bath," he says. "Tell the Mayor. He has been worried."
d "It is all right," says Otto. "I have been in creeks." He says it as if it was a joke, and then he looks at the water for a moment as if it was not.
i buttered toast ; burnt sugar , butter biscuit
y Otto stops with it half way to his mouth. "Toast," he says. "It is the burnt bit. Somebody I knew always..." He looks at the cone for a long time. "It is gone," he says. "It was right there. It had flour on its hands." Then he eats it, every crumb, very carefully, as if it might still tell him.
n "I am not hard to please," says Otto, eating it. "I have eaten a candle. This is close."
z "...burn the first one... it is for the birds..."
nell
w Nell gives a scream that empties half the square. Then she puts her hand over her mouth. "Sorry," she says. "Habit."
d "Forty years of making other people jump," says Nell, "and you creep up on ME."
i butter biscuit ; vanilla , buttered toast
y "That is good butter," says Nell. "That is honest butter." She takes half of it to Otto, across the whole square, with her hand held under it so that no drop is lost.
n "I would have left it in for four more minutes," says Nell. It is ice cream. She means it all the same.
z "...if we ever lose each other... at the house..."
`.split('\n')) { const l = raw.trim(); if (!l) continue; if (/^[a-z]+$/.test(l) && l.length > 1) { cur = FESTSAY[l] = {}; continue; } cur[l[0]] = l[0] === 'i' ? l.slice(2).split(';').map(q => q.split(',').map(x => x.trim())) : l.slice(2); } }
// the stand: what it is called, its colour, and how it is written on the board
const SCOOPS = { vanilla: 'f8f0d0', chocolate: '7a4a30', strawberry: 'f08aa8', coffee: 'a8785a', coconut: 'fdfaf4', mango: 'f8b03c', lemon: 'f8ea6a', blueberry: '6a6ac8', 'sea salt': 'a8d8e4', 'burnt sugar': 'c07a2c', honey: 'f0b838', ginger: 'e8d08a', banana: 'fbe48a', chilli: 'e0482c', lavender: 'b89ae0', 'black sesame': '5a545e', 'green tea': '9ac46a', 'plain milk': 'f4f4f8', cheese: 'f4d878', 'purple yam': '9a5ac0', 'roasted corn': 'e8b03a', 'buttered toast': 'c89050', 'butter biscuit': 'e0b878', pine: '4a8a5a', blue: '4ab0f4', sardine: '9aa8b8', 'the expensive one': 'ffd84a' };
// nearly right, or simply an ice cream on a hot day. Said by anybody
const ICEMID = ['eats it quickly, because it is hot, and says that it is very good. It is said quite kindly. It is not said twice.', 'nods, and licks, and nods. It is a good ice cream. It is somebody\'s favourite. You have nearly got it.', 'says "Ooh", and then "Mm", and then, after a while, "It is NEARLY it."', 'thanks you, and means it. You can see that there is a better one, though. You can see it round the eyes.'];
// before you shoot: what they say tells you how it will go
const SPLASHPRE = { friend: ['is looking at the water gun, and then at you, and is trying very hard not to smile. "You would not dare."', 'takes a step back, and laughs. "No. No. I know that face."', 'says: "Whatever you are thinking of, I thought of it first."', 'has already rolled up both sleeves.'], not: ['is standing in the only shade there is. "Good afternoon," and nothing else.', 'looks at the water gun. "Those are for the children, I think."', 'says: "I came because everybody comes." It does not sound like an invitation.', 'has put on something nice today, and has sat down very carefully.'] };
