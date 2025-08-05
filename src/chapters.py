"""
Contains all chapter data for Mucki and Koda.
Each chapter includes a story segment and three answer options,
with traits and friendship score impacts.
"""

# --- Mucki ---

mucki_chapters = {
    1: {
        "text": """The tall, bald human brings a weird, new creature into my empire. It’s small and black and it stinks. He carefully puts it down. It comes closer. I arch my back and hiss. It gets scared and hides behind the human. Then it slowly starts carefully proceeding forward again. I have defended this land for many years perfectly on my own. I can’t let my guard down and choose my next move with precision:\n""",
        "answers": [
            {
                "text": "I hiss, lunge, and swat at the little pest. Let it know this empire is mine and mine alone. (+1 Grudge)",
                "trait": "grudge",
                "score": -10,
            },
            {
                "text": "This battle isn’t worth my fur. I slip away, tail high, dignity intact. After all, dinner should be served in a few hours. (+1 Gluttony)",
                "trait": "gluttony",
                "score": 7,
            },
            {
                "text": "I hold my position, stare it down, and let silence speak for me. I am the boss. Everyone knows that. And I won’t share my position with anyone. (+1 Authority)",
                "trait": "authority",
                "score": 15,
            },
        ],
    },
    2: {
        "text": """The morning sun warms the concrete and after a long night of hunting mice and fireflies I want to rest for a minute. Suddenly the earth starts vibrating and shaking. An enemy attack? No, this is something different. Something fast and dangerous. I look up and see a dark spot in the distance. It appears to be coming closer. Oh no, it’s the new guy. I have got to quickly think of a plan:\n""",
        "answers": [
            {
                "text": "I jump on the pillar to not get tackled by this clumsy peasant. (+1 Sass)",
                "trait": "sass",
                "score": 7,
            },
            {
                "text": "Without a sound, I slip through the shortcut I’ve scouted before. No need to waste energy on fools. (+1 Composure)",
                "trait": "composure",
                "score": -10,
            },
            {
                "text": "I wait. Running away isn’t an option. Let the creature come – I will decide then whether it earns my attention… or my claws. (+1 Authority)",
                "trait": "authority",
                "score": 15,
            },
        ],
    },
    3: {
        "text": """The human opens the door. I guess, it is time for my supper. I enter. Thanks human, but I know the way to the food station myself. I place my bottom on the kitchen tiles right in front of the cold and mysterious machine that stores my meals. Can’t be much longer now. I hear the sound of the entrance door opening again. That vicious smell. Almost makes me throw up a hairball. Why is IT in the house? Usually, no outside monsters allowed. Oh no, here it comes, sprinting like a dimwit into my personal space:\n""",
        "answers": [
            {
                "text": "I proceed to my defense position. Arched back, raised fur and hissing. (+1 Grudge)",
                "trait": "grudge",
                "score": -10,
            },
            {
                "text": "As long as it doesn’t disturb me when dinner is served, I don’t mind it wagging its tail and sniff my body. (+1 Kindness)",
                "trait": "kindness",
                "score": 15,
            },
            {
                "text": "I use its sudden appearance to my advantage and jump on the counter where my food bowl is already prepared waiting to be put on the ground. The creature can’t reach me AND I get to eat early. (+1 Gluttony)",
                "trait": "gluttony",
                "score": 7,
            },
        ],
    },
    4: {
        "text": """After Breakfast, I jump onto the bench next to the human, who still eats his meal and solves his daily puzzles. Sometimes, I even get a piece of ham. I hope today is that day as well. I lie down and act like I don’t want anything. Works every time. Then the black void enters the kitchen. Ugh, why is IT in the house, while we are chilling so nicely? However, the human doesn’t seem opposed by his presence. No, the creature even gets pets from the person. Why do I not get any? Maybe I have to get his attention somehow:\n""",
        "answers": [
            {
                "text": "I lunge and jump on the intruder, then hiss at the little black pest. No one, disturbs my morning time with the human. (+1 Grudge)",
                "trait": "grudge",
                "score": -10,
            },
            {
                "text": "I use the new carpet in the hallway as a scratching post. (+1 Sass)",
                "trait": "sass",
                "score": 7,
            },
            {
                "text": "I get on the human’s lap, signaling him I want pets and cuddles as well. The new guy can stay, but it can’t take away my spotlight. (+1 Kindness)",
                "trait": "kindness",
                "score": 15,
            },
        ],
    },
    5: {
        "text": """I wake from the chirping of the birds. A quick stretch and then I walk to the house. Okay, it is not here yet. While I look around for possible enemies, the entrance door opens. I want to enter, but the black creature is faster. Startled, but still determined to get my food, I don’t move a muscle. Not today, you stinky peasant. The human scolds the creature, while it shamefully lays back down onto the blanket. That’s what you get for being so intrusive. I make my way to the kitchen. It’s not meal time yet, but what if something changes in the schedule? Then I have to be the first to arrive or else nothing is left. While I patiently sit on the kitchen tiles, I hear a faint whimpering coming from the mudroom. Great, now it is sad:\n""",
        "answers": [
            {
                "text": "I ignore it and keep waiting for the cold door in front of me to open. Last time I wasn’t there in time, and I got nothing. That won’t happen again. (+1 Gluttony)",
                "trait": "gluttony",
                "score": 7,
            },
            {
                "text": "I walk through the open crack of the mudroom, swat my paw at its stupid countenance, hiss to make it shut up. (+1 Grudge)",
                "trait": "grudge",
                "score": -10,
            },
            {
                "text": "I stick my head through the crack to look at this creature and what it’s up to. It looks sad and hurt, I kind of feel sorry for it. The void looks up and we meet eyes. I suppose I could give it some company. Just this once. (+1 Kindness)",
                "trait": "kindness",
                "score": 15,
            },
        ],
    },
    6: {
        "text": """I sleep till noon on this fateful day. The carpet in the living room is quite comfortable and warm at this hour. The black creature still lingers around somewhere, but I haven’t made contact with it yet. I yawn and reposition myself. Ready for my nap after a nap. When I suddenly perceive a familiar sound of a foe, I haven’t heard in a long time. It’s the loud and scary machine that looks like the antichrist in persona. Why the human has it in the house is still a mystery to me. I get up, ready to hide, cause this attacker can’t be beaten. From distance I notice the black void yelping and running away. I have to act fast, or else I am next:\n""",
        "answers": [
            {
                "text": "I quickly hide in the upstairs bedroom. The loud machine usually stays downstairs. In the sleeping chamber is also a soft and cozy bed, perfect time for a nap, while I wait for the storm to end. (+1 Composure)",
                "trait": "composure",
                "score": 7,
            },
            {
                "text": "I run to the kitchen where my usual hiding spot is. under the dinner table. The tablecloth is long enough to be out of sight from enemies. I notice the black void is already hiding here terrified. Well, at least we have one shared enemy. (+1 Kindness)",
                "trait": "kindness",
                "score": 15,
            },
            {
                "text": "I hiss at the machine as it closes in. It’s no use, I can’t escape from this. Not this time. But then I see my escape route - the black barking creature rushes in, and I seize the moment. I dodge the machinery, sprint to the void and scratch it as I run past it. (+1 Grudge)",
                "trait": "grudge",
                "score": -10,
            },
        ],
    },
    7: {
        "text": """I hear it. That divine rattle. That blessed clink of treasures. The human drops the treat box onto the kitchen counter. Then, like the clueless giant he is, he walks away. I try. I leap. I climb the counter. I reach the box, but its sealed shut and my tiny teeth and paws can’t open it. Then – claws on tile. The black creature enters. Of course. Of all moments. It looks at me. Then at the treat box. Don’t tell me… it wants to help? Or sabotage me? Can I really trust this guy?\n""",
        "answers": [
            {
                "text": "I hiss at the intruder. No one steals my treats. I try to open it on my own, but the box won’t budge. My stomach rumbles, but my pride is louder. (+1 Authority)",
                "trait": "authority",
                "score": 7,
            },
            {
                "text": "I nudge the box closer to the edge and push it on the kitchen floor. Maybe the void can help me. It nibbles on the cap and then a promising sound – the box is open. I jump down and we can share the treats in peace. (+1 Kindness)",
                "trait": "kindness",
                "score": 15,
            },
            {
                "text": "I lean over and flick the box off the counter. It lands in the trash bin with a thud. Oops. Guess no one’s getting treats today. (+1 Sass)",
                "trait": "sass",
                "score": -10,
            },
        ],
    },
}

# --- Koda ---

koda_chapters = {
    1: {
        "text": """My new master carries me over to my new roommate. He is the same size as me and super fluffy. I am put down on the ground and I sniff around. Are you my new friend? He hisses and arches his back. Uh oh, I don’t think he is very pleased to meet me. I make a step backwards and carefully observe the situation. Maybe he is not an enemy, maybe he is just surprised to finally have a playmate:\n""",
        "answers": [
            {
                "text": "I get closer and try to sniff my fluffy roommate’s face. He hisses – I bark. Don’t scare me stranger! (+1 Bravery)",
                "trait": "bravery",
                "score": -10,
            },
            {
                "text": "I hide behind the legs of my master. This new “friend” doesn’t seem friendly at all. I have to be cautious. (+1 Caution)",
                "trait": "caution",
                "score": 7,
            },
            {
                "text": "I look him in the eyes. They are full of spite, but I don’t care. I am sure, we will soon be the best companions. (+1 Friendliness)",
                "trait": "friendliness",
                "score": 15,
            },
        ],
    },
    2: {
        "text": """It’s a beautiful sunny day and I get to run around in the garden. That’s the biggest garden I’ve ever seen. So many new things: flowers, trees, concrete - and so much space to play! I grab my ball that master gave me yesterday. But no one is here to play with me. Oh, who is that? It’s my fluffy roommate who just entered the garden. Maybe he wants to play with me. With the ball between my teeth, I go over to him:\n""",
        "answers": [
            {
                "text": "I drop the ball in front of him. He just stares at it. I give it a little nudge with my nose in his direction. (+1 Playfulness)",
                "trait": "playfulness",
                "score": 15,
            },
            {
                "text": "I freeze when he arches his back. I drop the ball and instantly start barking. Maybe he is not ready to play yet. (+1 Caution)",
                "trait": "caution",
                "score": -10,
            },
            {
                "text": "As soon as he sees me, he turns around. Oh no, I can’t let him get away. I dash after him, drop the ball and trip over my paws. (+1 Impulsiveness)",
                "trait": "impulsiveness",
                "score": 7,
            },
        ],
    },
    3: {
        "text": """I lie on the floor in the living room. It’s already dark outside and my master is eating dinner in front of the TV. My fluffy roommate lies to the left of my master’s feet. I’m on the right. We both watch him eat his meal. It smells delicious as the odor enters my nose. Then suddenly a piece of meat falls on the floor. I look at my master and then at the meat and then again at my master. However, my fluffy roommate has also noticed the savory piece:\n""",
        "answers": [
            {
                "text": "My furry housemate is faster than me. But I don’t care, I have seen a similar looking sausage-shaped chunk earlier in a box full of sand. I quickly rush over and eat it. (+1 Impulsiveness)",
                "trait": "impulsiveness",
                "score": 7,
            },
            {
                "text": "I bark and scare my roommate away. Now that meat is all mine. I chomp it down and it tastes so yummy. (+1 Bravery)",
                "trait": "bravery",
                "score": -10,
            },
            {
                "text": "I look at my hairy counterpart and wait his reaction. Just this once, I let him have it. Maybe then we can be friends. (+1 Friendliness)",
                "trait": "friendliness",
                "score": 15,
            },
        ],
    },
    4: {
        "text": """It’s a beautiful afternoon. I’m zooming through the garden when Master appears – broom in hand. The scratchy beast scrapes the ground like it wants to fight me. I bark. It keeps coming. Then I see my fluffy roommate sitting on the porch, calm as ever. He just watches. Not scared. Not moving. I bark again. He blinks once. Maybe… just maybe… I’m the only one who sees the danger:\n""",
        "answers": [
            {
                "text": "I bark louder and start running circles around the broom. The wind is on my side. The ball of fluff flicks one ear and looks away. (+1 Playfulness)",
                "trait": "playfulness",
                "score": 7,
            },
            {
                "text": "I duck behind a flower pot and crawl slowly toward the porch. If my fluffy friend isn’t scared, maybe I don’t have to be either. (+1 Caution)",
                "trait": "caution",
                "score": 15,
            },
            {
                "text": "I rush the broom and bite it. The bristles explode in my face. I cough. The cat sighs, stands up, and walks off the porch like he’s seen enough. (+1 Impulsiveness)",
                "trait": "impulsiveness",
                "score": -10,
            },
        ],
    },
    5: {
        "text": """The pigs are getting food. I love the pigs. I trot closer, tail wagging, nose up – and *ZZZT*. Ow! The mean string got me again! Why is it there? It looks normal, but it bites! I shake my head and back up. As I turn around, I noticed my furry housemate, sitting in the grass nearby. Watching. Always watching. He’s not laughing, but he’s definitely judging. I stare at the fence. I stare at him. I need to act like this didn’t happen:\n""",
        "answers": [
            {
                "text": "I get closer again, slowly. I must defeat the fence. (+1 Bravery)",
                "trait": "bravery",
                "score": -10,
            },
            {
                "text": "I bark at the fence, then strut back toward the cat like nothing happened. (+1 Pride)",
                "trait": "pride",
                "score": 7,
            },
            {
                "text": "I sit next to the fluff and watch the pigs from a distance. I can be smart too. (+1 Caution)",
                "trait": "caution",
                "score": 15,
            },
        ],
    },
    6: {
        "text": """I love grandma’s garden. So many colors. So many smells. And the best part? Toys growing out of the ground. I bite one. It tastes weird. I bite another. That one comes with dirt – jackpot! Then I hear it. My name was called. Uh oh. That was grandma's voice. I look down at the flower in my mouth. Then up. There he is. My feline roommate on the porch, staring at me with a disappointed look. What now? Run? Play dead? Offer tribute?\n""",
        "answers": [
            {
                "text": "I dig up a whole clump and bolt across the yard. I am the Flower King. Dirt flies. I glance at the cat mid-sprint – he’s gone. Guess royalty doesn’t attend garden riots. (+1 Playfulness)",
                "trait": "playfulness",
                "score": -10,
            },
            {
                "text": "I sit with the flower in my mouth like it’s a medal of honor. I slowly tilt my head. The cat squints at me like he’s judging a painting he hates but can’t stop looking at. (+1 Pride)",
                "trait": "pride",
                "score": 7,
            },
            {
                "text": "I walk over to the porch, drop the flower at my fluffy roommate’s paws, and step back. He doesn’t hiss. Doesn’t blink. Just sits there. I think… he accepts it. (+1 Friendliness)",
                "trait": "friendliness",
                "score": 15,
            },
        ],
    },
    7: {
        "text": """I hear a distinct rattle coming from the kitchen. Soon after, Master walks out the door. Then – *THUD*. The sound continues. I trot in. There he is. The feline ball of fur perched on the counter, pawing at the treat box. We lock eyes. No hiss. Just a look. Maybe… I can help. I walk closer and sit down, tilting my head – the way I do when I want belly rubs. He watches. Then the treat box falls to the floor. It’s right in front of me now. He’s still up there. Waiting...\n""",
        "answers": [
            {
                "text": "I nudge the box and chew on the lid gently. It pops open – jackpot. The cat hops down, and we share the treasure without a word. (+1 Friendliness)",
                "trait": "friendliness",
                "score": 15,
            },
            {
                "text": "I bark at him – loud. This is not allowed! I run to the door to summon Master. No one should be stealing. Especially not him. (+1 Bravery)",
                "trait": "bravery",
                "score": -10,
            },
            {
                "text": "I start to step toward the box… but then I see the table leg. It looks exactly like my chew toy. I nibble. The cat sighs above me. (+1 Playfulness)",
                "trait": "playfulness",
                "score": 7,
            },
        ],
    },
}
