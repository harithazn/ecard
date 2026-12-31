// ---------- falling in love: the words ----------
// Every person who can marry is grown up. One line each: temper, favourite place for an evening, the kind of work they admire.
const FANCY = {}; `mei bold mountain mining|jaya shy jungle foraging|ravi warm village cooking|nurul dreamy mountain mining|kai bold beach fishing|lani dreamy beach foraging|dewi warm village farming|hana wry jungle foraging|hakim wry bandar fishing|zara bold bandar combat|nadia wry bandar combat|gemala bold bandar mining|priya wry mountain mining|inara dreamy beach fishing|kenji shy bandar cooking|tariq bold beach fishing|elok shy bandar mining|wira warm bandar combat|anis dreamy highland farming|yuki dreamy highland foraging|sofea warm village farming|faris wry bandar cooking|mutiara shy stilt fishing|jai wry stilt foraging|bunga warm stilt farming|dayang bold stilt fishing|kumbang wry stilt farming|intan warm stilt cooking|seri shy highland farming|jati shy highland foraging|orked wry jungle farming|bayu dreamy highland foraging|langit dreamy mountain mining|sutera warm highland farming|embun dreamy highland foraging|rimau shy jungle combat|altan bold padang combat|sarnai shy padang foraging|zolzaya bold padang combat|jebat bold padang combat|delima wry padang farming|nila shy village farming|kuntum wry village cooking|dian warm village cooking|lampu shy village combat|serai wry jungle foraging|gema dreamy jungle foraging`.split('|').forEach(l => { const [id, temper, place, skill] = l.split(' '); FANCY[id] = { temper, place, skill }; });
const DATES = {
  beach: ['Sundown Beach', 'beach.boat', 'The tide is out and the sand is still warm. You walk along the edge where the water comes to look at your feet and goes away again.'],
  village: ['Banana Creek', 'village.board', 'The lamps are lit around the square and somebody is frying bananas. You share one paper cone, and there is an unspoken fight over the last piece.'],
  mountain: ['Highridge', 'mountain.caves', 'From up here you can see the whole island, with its lights coming on one at a time. You try to guess whose is whose.'],
  jungle: ['Greenveil Jungle', 'jungle.hut', 'The fireflies come down to the river after dark, thousands of them, all blinking slightly out of time. Neither of you wants to be the first to talk.'],
  bandar: ['Merbau Port', 'bandar.trishaw', 'The city is loud and golden. You get lost twice, on purpose the second time, and end up on a rooftop with somebody\'s very friendly cat.'],
  stilt: ['Driftwood Village', 'stilt.floatshop', 'You borrow a canoe and let it drift between the houses. Every window has a different song in it.'],
  highland: ['Dewfall Hills', 'highland.teahouse', 'The mist comes over the tea hills like milk into a cup. The two of you share one blanket and one very small pot of tea.'],
  padang: ['Windgrass Plains', 'padang.camp', 'There is nothing on the grass for miles but the two of you and the sky. You lie down in it. The stars are doing their best work tonight.'],
};
const DATESAY = { // what you say, and which tempers it reaches
  quiet: [['Say nothing, and move a little closer', 'You do not say anything. {n} does not either. It is the best conversation you have had all week.'], ['Ask what they are thinking about', '{n} starts with "nothing" and then talks for an hour. You hear about a lost dog, a bad winter and a plan nobody else knows.']],
  funny: [['Make up a story about the people passing by', 'By the end, two innocent strangers are spies and a chicken is the mastermind. {n} is laughing too hard to stand.'], ['Admit how long it took you to choose a shirt', '"Four shirts?" says {n}. "Four?" There is a long pause. "It was six for me."']],
  brave: [['Hold out your hand', '{n} looks at your hand for one whole second, then takes it as if it was the plan all along.'], ['Say it plainly: I am happy when you are here', '{n} goes very still. "Say it again," comes the answer. "I want to be sure I heard it right."']],
};
const REACHES = { shy: ['quiet'], dreamy: ['quiet', 'brave'], warm: ['funny', 'quiet'], wry: ['funny'], bold: ['brave'] };
const ADMIRER = ['You were working in the field yesterday and you were singing. You do not know the words to that song. Please never learn them.', 'I walked past your gate three times today. I do not live in that direction. I do not live in any of those directions.', 'Somebody asked me what I was smiling at. I said the weather. It was raining.', 'I have written this letter five times. This is the short one. You are very easy to look for in a crowd.', 'I kept back the good mangoes for you, and then I was too shy to give them to you, and then I ate them. I am sorry. They were very good.'];
const CONFESS = {
  shy: '{n} has been standing by your side for a while, turning something over in one hand. "I practised this," says {n}. "It was longer." A deep breath. "I like you. That was the main part."',
  bold: '"I am going to say this once and then we can both pretend to look at the sea," says {n}. "I think about you all the time. It is very inconvenient. Walk out with me."',
  wry: '"Bad news," says {n}. "I have fallen for somebody. Works outdoors. Talks to chickens. Always has mud on one knee." You look down at your knee. "Yes," says {n}. "That one."',
  warm: '{n} hands you a cup of something hot and does not let go of it. "I made two," says {n}. "I keep making two. I think my hands worked it out before I did."',
  dreamy: '"I had a dream that you were late," says {n}, "and I was so glad when you came that I woke up. Then I came to see if it was true." A small smile. "It is a bit true, isn\'t it?"',
};
const SWEET = {
  shy: ['I saved you a seat. I saved you all the seats, really.', 'I told my mother about you. Only your name. It took an hour.', 'You have a leaf in your hair. No, leave it. It suits you.'],
  bold: ['There you are. The day can start now.', 'I beat somebody in an argument about you today. I said you were perfect. They said nobody is. They were wrong.', 'Race you to the well. The loser has to say something nice.'],
  wry: ['Oh, it is you. I was hoping for somebody famous. Kiss on the cheek? Fine. If we must.', 'People keep asking if we are together. I say we are only pretending, and that we are very good at it.', 'I would write you a poem but nothing rhymes with what I mean.'],
  warm: ['Have you eaten? Do not lie. I can tell by your ears.', 'I put a little extra in the pot these days. Just in case somebody walks by.', 'You look tired. Sit here. I will be tired with you.'],
  dreamy: ['The moon was out this morning. I waved. I thought you might be looking at it too.', 'Everything has been slightly yellow since we met. I mean that in a good way.', 'If you were a season you would be the first week of spring.'],
};
const MARRIED = {
  shy: ['Good morning. I am still not used to saying it to you first.', 'The house makes a different sound when you come home. I listen for it.', 'I put our cups next to each other on the shelf. That is all. I wanted to tell somebody.', 'It is raining. We could just stay in. We could be very good at that.'],
  bold: ['Up! The sun is up, the hens are up, and I am married to you. What a day.', 'I arm-wrestled Miles for a new shelf. We have a new shelf.', 'If anybody asks, I let you win at cards.', 'I was thinking about the wedding. I would do it again tomorrow. With more cake.'],
  wry: ['You talk in your sleep. Mostly about pumpkins. I am trying not to be jealous.', 'I fixed the door. Now it squeaks in a different key.', 'I love you. The hat, I am still deciding about.', 'Somebody has eaten the last tart. I am not saying who. I am saying there are two of us, and I know that it was me.'],
  warm: ['There is something warm on the stove. Take it slowly today.', 'I hung your work clothes in the sun. They smell like morning now.', 'You do not have to finish everything today. The field will still be there. So will I.', 'I asked the hens how they were. They complained about you. Very fondly.'],
  dreamy: ['I woke up early to watch the light come across the floor. It reaches your side first.', 'I think the house likes us. It creaks more softly.', 'Let us never fix the hole in the fence. A small bird uses it.', 'Do you ever think how many boats had to miss each other for us to meet?'],
};
const TREAT = { shy: 'ginger_tea', bold: 'satay', wry: 'kaya_toast', warm: 'nasi_lemak', dreamy: 'mango_sticky_rice' };
