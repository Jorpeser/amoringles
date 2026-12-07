import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../../scripts'))
from ws import *

I = "The exercises get harder step by step. Do them <strong>without</strong> looking at the lesson, then check the answer key and write your score in each box."
MOD = ('A2', 6, 'Stories &amp; Checkpoint')
P = 'a2/m6/'
TRAPS = '<strong>Watch out!</strong> '

# ------------------------------------------------------------------ 6.1
sheet(P + '01-grammar-past-continuous', *MOD, 'Grammar', 'Past Continuous vs Past Simple (when / while)', 1, I, [
    fill('Past continuous', 'Complete with the past continuous (<i>was / were + -ing</i>).', [
        'At 8 pm last night, I [was watching] (watch) TV.', 'They [weren\'t sleeping] (not / sleep) when the phone rang.', '[Were] you [working] (work) at 6 am this morning?',
        'We [were having] (have) dinner when the lights went out.', 'It [was raining] (rain) when I left home.', 'What [was] he [doing] (do) at nine o\'clock?'], long=True, stage='Warm-up',
         tip='<strong>Past continuous</strong> = the background action (in progress). <strong>Past simple</strong> = the short event that interrupts: <i>I was cooking when the phone rang.</i>'),
    circle('when or while?', 'Choose the correct word.', [
        '{While*|When} I was walking home, it started to rain.', 'The phone rang {when|while*} I was in the shower.', '{While*|When} she was cooking, he was setting the table.', 'I saw an old friend {when|while*} I was shopping.',
        'We were having dinner {when*|while} the lights went out.', '{While*|When} the teacher was talking, a student fell asleep.'], stage='Practice',
           ),
    match('Background + interruption', 'Draw a line from each beginning to the best ending.', [
        ('I was cooking dinner', 'when the phone rang.'), ('She was crossing the street', 'when a car stopped suddenly.'), ('We were watching a film', 'when the power went out.'), ('They were playing football',
         'when it started to rain.'), ('He was sleeping', 'when the alarm went off.')]),
    rewrite('Join the sentences', 'Join each pair with <i>when</i> or <i>while</i>. Change the tense if needed.', [
        ('I was cooking. The phone rang.', 'I was cooking when the phone rang.'), ('She was reading. He was watching TV.', 'While she was reading, he was watching TV.'), ('We were walking in the park. We saw a rainbow.', 'We were walking in the park when we saw a rainbow.'),
        ('He was driving. His phone rang.', 'He was driving when his phone rang.'), ('I was sleeping. Somebody knocked on the door.', 'I was sleeping when somebody knocked on the door.')], arrow=' →<br>'),
    cloze('The story', 'Complete with the past continuous or the past simple.', [
        'Yesterday I [was walking] (walk) in the park when I [saw] (see) my old teacher. She [was sitting] (sit) on a bench and [was reading] (read) a book. I [said] (say) hello and we [talked] (talk) for an hour.'], stage='Challenge'),
    order('Order the words', None, [
        ('was / I / when / raining / left / it', 'It was raining when I left.'), ('were / What / you / doing / ?', 'What were you doing?'), ('wasn\'t / He / when / listening / I / called', "He wasn't listening when I called."),
        ('While / reading / was / I / she / cooked', 'While I was reading, she cooked.'), ('they / Were / sleeping / ?', 'Were they sleeping?')]),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('I was walk home.', 'I was walking home.'), ('While I walked, it started to rain.', 'While I was walking, it started to rain.'), ('When I was arriving, he left.', 'When I arrived, he left.'),
        ('They was playing football.', 'They were playing football.'), ('I was cooking, when the phone was ringing.', 'I was cooking when the phone rang.'), ("I wasn't hear you.", "I wasn't listening / I didn't hear you.")],
            tip=TRAPS + 'Spanish <i>estaba caminando</i> = <i>I was walking</i> (never <i>was walk</i>). Short events (<i>arrived, rang, left</i>) use the past simple.'),
    write('Describe a scene', 'Write 4 sentences describing what different people were doing at a specific moment yesterday (e.g. at 7 pm).', 4,
          "At 7 pm yesterday I was cooking dinner. My brother was playing video games. My mother was talking on the phone, and my father was watching the news.", 8),
], cando=['I can say what was happening at a specific moment.', 'I can use <i>when</i> and <i>while</i>.', 'I can combine past continuous and past simple.'])

# ------------------------------------------------------------------ 6.2
sheet(P + '02-grammar-connectors', *MOD, 'Grammar', 'Connectors, Sequencers &amp; Adverbs of Manner', 2, I, [
    fill('because, so or but?', 'Complete with <i>because, so</i> or <i>but</i>.', [
        'I was tired, [so] I went to bed early.', 'She likes the beach, [but] she doesn\'t like swimming.', 'We stayed inside [because] it was raining.', 'He wanted to go, [but] he didn\'t have time.',
        'It was cold, [so] I wore a coat.', 'I didn\'t go out [because] I was ill.'], stage='Warm-up',
         tip='<strong>because</strong> = reason. <strong>so</strong> = result. <strong>but</strong> = contrast. Sequencers: <i>First, Then, After that, Finally</i>.'),
    grid('Adverbs of manner', 'Write the adverb form of each adjective. Watch the spelling.', ['Adjective', 'Adverb'], [['quiet', ''], ['careful', ''], ['happy', ''], ['good', ''], ['slow', ''], ['easy', ''], ['fast', ''], ['bad', '']],
         ['quiet → quietly', 'careful → carefully', 'happy → happily', 'good → well', 'slow → slowly', 'easy → easily', 'fast → fast', 'bad → badly'], 8),
    circle('Choose the correct word', None, [
        'She sang {beautiful|beautifully*}.', 'He drives {careful|carefully*}.', 'They speak English {good|well*}.', 'It was an {easy*|easily} exam.', 'She ran {fast*|fastly}.', 'He answered {quick|quickly*}.'], stage='Practice'),
    rewrite('Add the adverb', 'Rewrite each sentence adding the adverb form of the adjective in brackets.', [
        ('She closed the door. (quiet)', 'She closed the door quietly.'), ('He answered the question. (quick)', 'He answered the question quickly.'), ('They walked home. (slow)', 'They walked home slowly.'),
        ('She plays the piano. (good)', 'She plays the piano well.'), ('He works. (hard)', 'He works hard.')], arrow=' →<br>'),
    cloze('A cohesive paragraph', 'Complete the story with <i>First, because, so, Then, but</i>.', [
        '[First], I woke up late [because] my alarm didn\'t ring. [So] I missed the bus, I had to walk to work. [Then] I ran the last part of the way, [but] I still arrived a few minutes late.'], bank='First · because · so · Then · but', stage='Challenge'),
    rewrite('Order the sentences', 'Number the sentences 1–5 to make a routine. Write the number after the arrow.', [
        ('Then I got dressed.', '2'), ('First, I got up at seven.', '1'), ('After that, I had breakfast.', '3'), ('Finally, I left home.', '5'), ('Next, I brushed my teeth.', '4')], arrow=' → '),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('She speaks very good English.', 'She speaks very well / English very well.'), ('He drives very fastly.', 'He drives very fast.'), ('Because it was raining, so we stayed in.', 'Because it was raining, we stayed in.'),
        ('I was tired but I went to bed.', 'I was tired, so I went to bed.'), ('She sang happy.', 'She sang happily.'), ('We were happy, because we won.', 'We were happy because we won.')],
            tip=TRAPS + '<i>good</i> (adjective) → <i>well</i> (adverb). Never use <i>because</i> and <i>so</i> together in the same sentence.'),
    write('Your morning', 'Write 5 sentences about your morning with sequencers (<i>First, Then, After that, Finally</i>), <i>because, so</i> and an adverb.', 5,
          "First, I got up late because my alarm didn't ring. Then I had breakfast quickly. After that, I ran to the bus stop. I missed the bus, so I walked to school. Finally, I arrived ten minutes late.", 8),
], cando=['I can link ideas with <i>because, so, but</i>.', 'I can form and use adverbs of manner.', 'I can tell a sequence with First, Then, Finally.'])

# ------------------------------------------------------------------ 6.3
sheet(P + '03-vocabulary-feelings', *MOD, 'Vocabulary', 'Feelings, say / tell &amp; Movement Verbs', 3, I, [
    match('Feeling and situation', 'Draw a line from each feeling to its situation.', [
        ('relieved', 'You passed a difficult exam you were worried about.'), ('embarrassed', 'You fell over in front of everyone.'), ('jealous', 'Your friend got something you wanted.'), ('disappointed', 'Your team lost the final match.'),
        ('terrified', 'You see a huge spider on your bed.'), ('thrilled', 'You win a trip to Rome.')], stage='Warm-up'),
    circle('say or tell?', 'Choose the correct verb.', [
        'She {said|told*} me that she was tired.', "He didn't {say*|tell} anything.", 'Can you {say|tell*} me the truth?', 'They {said*|told} "hello" to everyone.', 'He {said|told*} us a funny story.', 'She {said*|told} that she was late.'], stage='Practice',
           ),
    match('Verbs of movement', 'Draw a line from each verb to its meaning.', [
        ('run', 'To move quickly on your legs.'), ('crawl', 'To move on your hands and knees.'), ('jump', 'To push your body off the ground into the air.'), ('climb', 'To move up something using your hands and feet.'),
        ('limp', 'To walk with difficulty because your leg hurts.'), ('tiptoe', 'To walk quietly on your toes.')]),
    wordsearch('Feelings word search', 'Find the feelings in the grid.', ['relieved', 'jealous', 'nervous', 'proud', 'excited', 'angry', 'scared', 'bored'], size=12),
    cross('Emotions crossword', 'Complete the crossword.', [('EMBARRASSED', 0, 0, 'A'), ('EXCITED', 0, 0, 'D'), ('BORED', 0, 2, 'D'), ('RELAXED', 0, 4, 'D'), ('ANGRY', 0, 6, 'D'), ('SCARED', 0, 8, 'D')],
          {'EMBARRASSED': 'You feel it after a mistake in public.', 'EXCITED': 'Very happy about something that will happen.', 'BORED': 'You feel it when there is nothing interesting to do.', 'RELAXED': 'Calm and without worries.', 'ANGRY': 'You feel it when someone is unfair to you.', 'SCARED': 'Frightened.'}, stage='Challenge'),
    cloze('Story cloze', 'Complete with the past simple of the verb in brackets or an adjective from the box.', [
        'She [ran] (run) to the station as fast as she could. When she got there, a man [told] (tell) her that the train had already left. She felt very [disappointed].'], bank='disappointed · relieved · jealous'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('He said me the truth.', 'He told me the truth.'), ('I am very embarazada.', 'I am very embarrassed.'), ('She told that she was tired.', 'She said that she was tired.'),
        ('I am agree.', 'I agree.'), ('I have fear of dogs.', "I'm scared of dogs."), ('He is very nervous person.', 'He is a very nervous person.')],
            tip=TRAPS + '<i>say</i> + words; <i>tell</i> + person (<i>tell me</i>). <i>embarazada</i> = <i>pregnant</i>; <i>embarrassed</i> = <i>avergonzado</i>. <i>Tengo miedo</i> = <i>I\'m scared</i>.'),
    write('Micro-story', 'Write a micro-story of 4 sentences using at least two feelings and one movement verb.', 4,
          "I was walking home when I heard a noise. I was terrified, so I ran to my house. When I got inside, I felt relieved. It was only my cat!", 8),
], cando=['I can name different feelings.', 'I can use <i>say</i> and <i>tell</i> correctly.', 'I can use movement verbs in a short story.'])

# ------------------------------------------------------------------ 6.4
RT = reading("It was a cold December evening. Lucia was walking home from work while it was snowing heavily. She was hurrying because she wanted to get home before it got dark.", "While she was crossing the park, she heard a strange noise coming from under a bench. She stopped and looked carefully. There, shivering in the cold, was a small brown dog. It had no collar, so Lucia knew it was lost.",
             "She didn't know what to do at first, but she couldn't just leave it there. She picked the dog up carefully and carried it home, wrapped in her scarf. When she got home, she gave it some warm milk and made it a bed near the heater.",
             "The next morning, she put up posters around the neighbourhood. Two days later, a very relieved family knocked on her door — it was their dog, Max, who had run away during a storm. They thanked Lucia again and again, and they became good friends afterwards.", head='A Short Story')
sheet(P + '04-reading-short-story', *MOD, 'Reading', 'A Short Story', 4,
      'Read the story. Notice how a story uses the <strong>past continuous</strong> for the scene and the <strong>past simple</strong> for the events.', [
    mcq('Choose the correct answer', 'Circle A, B or C.', [
        ('What was the weather like?', ['Rainy', 'Snowy', 'Sunny'], 1), ('Where did Lucia find the dog?', ['In the park', 'At her house', 'At work'], 0), ('How did Lucia carry the dog home?', ['In a bag', 'Wrapped in her scarf', 'In a box'], 1),
        ("How did the dog's family feel when they found it?", ['Angry', 'Relieved', 'Surprised'], 1)], cols=1, stage='Understanding'),
    rewrite('Order the events', 'Number these events in the order they happened, 1 to 5. Write the number after the arrow.', [
        ('Lucia gave the dog warm milk.', '3'), ('Lucia heard a noise under a bench.', '2'), ("The dog's family knocked on her door.", '5'), ('Lucia put up posters.', '4'), ('Lucia was walking home from work.', '1')], arrow=' → '),
    tf('True or False?', None, [
        ('It was raining when Lucia was walking home.', False, 'it was snowing'), ('The dog had a collar.', False, 'no collar'), ('Lucia took the dog to a vet.', False, 'she took it home'),
        ('Lucia put up posters the next morning.', True, None), ('The dog ran away during a storm.', True, None), ('Lucia and the family became friends.', True, None)]),
    match('Find the word', 'Draw a line from each word in the story to its meaning.', [
        ('shivering', 'shaking because of cold'), ('collar', 'a band around a dog\'s neck'), ('wrapped', 'covered all around'), ('relieved', 'happy because a worry is over'), ('neighbourhood', 'the area around your home')], stage='Using the language'),
    fill('Verbs from the story', 'Write the past simple of each verb.', [
        'hear → [heard]', 'stop → [stopped]', 'know → [knew]', 'carry → [carried]', 'give → [gave]', 'run → [ran]'], cols=3),
    rewrite('Why do you think…?', 'Answer with your own ideas, based on the text. Write a full sentence.', [
        ('Why did Lucia know the dog was lost?', 'Because it had no collar.'), ('Why do you think Lucia and the family became friends?', 'Because she saved their dog and they were very grateful.'),
        ('What would you do if you found a lost dog?', 'I would take it home and look for its owner.')], arrow=' →<br>'),
    cloze('Complete the summary', 'Complete the summary with words from the box.', [
        'Lucia was [walking] home in the snow when she [heard] a noise. She found a lost [dog] under a bench and carried it [home]. The next day she put up [posters], and two days later the dog\'s [family] came to her door.'],
          bank='walking · heard · dog · home · posters · family'),
    write('Continue the story', 'Write 3–4 sentences about what happened the next week. Use the past simple and past continuous.', 4,
          "The next week Lucia was walking in the park when she saw Max again. He was running and playing with the family. They invited her for dinner and she brought some biscuits for the dog.", 8),
], cando=['I can understand a short story.', 'I can order the events of a story.', 'I can write a short continuation.'], pre=RT)

# ------------------------------------------------------------------ 6.5
SC = '<div class="reading-text"><p><strong>Scene 1:</strong> A woman is standing at a bus stop in the rain, looking at her watch anxiously.<br><strong>Scene 2:</strong> The same woman is running down the street, holding her bag over her head.<br><strong>Scene 3:</strong> The woman is sitting in a café, laughing with a friend, both completely soaked but happy.</p></div>'
sheet(P + '05-writing-picture-story', *MOD, 'Writing', 'A Story from Three Scenes', 5,
      'Today you write a story from three pictures. <strong>The scenes decide the story:</strong> you must write about all three, in order.', [
    match('Narrative phrases', 'Draw a line from each phrase to its function.', [
        ('One rainy morning…', 'start the story'), ('While she was waiting…', 'set the scene'), ('Suddenly…', 'introduce an event'), ('After that…', 'continue'), ('In the end…', 'finish the story')], stage='Warm-up'),
    circle('Past simple or continuous?', None, [
        'It {rained|was raining*} when she left the house.', 'She {looked*|was looking} at her watch and ran.', 'While she {ran|was running*}, her bag fell.', 'Suddenly a car {stopped*|was stopping}.', 'They {laughed*|were laughing} and ordered two coffees.', 'She {waited|was waiting*} for the bus when it started to rain.']),
    cloze('Story model', 'Complete with <i>was waiting, was raining, ran, felt, arrived, because, so</i>.', [
        'Clara [was waiting] for the bus in the rain. She was worried [because] she was late for a meeting. When the bus did not come, she [ran] down the street [so] she could catch a taxi. In the end she [arrived] at a café, where a friend was waiting. She [felt] happy even though she was soaked.'],
          bank='was waiting · ran · because · so · arrived · felt', stage='Practice'),
    rewrite('Add details', 'Make each sentence more interesting with a feeling, an adverb or a connector.', [
        ('The woman looked at her watch.', 'The woman looked at her watch anxiously because she was late.'), ('She ran down the street.', 'She ran quickly down the street while it was raining.'),
        ('She sat in a café.', 'She sat in a café and laughed happily with her friend.'), ('Her friend was there.', 'Her friend was waiting for her, so she felt relieved.')], arrow=' →<br>', stage='Challenge'),
    order('Order the words', None, [
        ('was / raining / It / the / when / she / left', 'It was raining when she left.'), ('running / She / the / down / was / street', 'She was running down the street.'), ('In / happy / the / she / end / was', 'In the end she was happy.'),
        ('because / She / late / was / hurried / she', 'She hurried because she was late.'), ('they / Finally, / laughed / together', 'Finally, they laughed together.')]),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('While she ran, it started to rain.', 'While she was running, it started to rain.'), ('She arrived, then she was happy.', 'She arrived and she was happy.'), ('Suddenly it was raining.', 'Suddenly it started to rain.'),
        ('She run to the station.', 'She ran to the station.'), ('The woman she was tired.', 'The woman was tired.'), ('Finally she arrive late.', 'Finally she arrived late.')]),
    grid('Plan your story', 'Complete your plan (words, not sentences).', ['Point', 'Your ideas'], [
        ['Who is she? Where is she going?', ''], ['Why is she in a hurry?', ''], ['Scene 2: what happens?', ''], ['What happens at the café?', ''], ['How does she feel at the end?', '']], 'Personal answers.', 5),
    write('Write your story', 'Write a story of 35 words or more based on the three scenes. Use the past simple, the past continuous and at least one connector.', 7,
          "Clara was standing at the bus stop in the rain because she was late for a meeting. When the bus did not come, she ran down the street, holding her bag over her head. Finally she arrived at a café, where her friend was waiting. They laughed because they were both soaked, but happy.", 10),
], cando=['I can write a story from pictures.', 'I can use past continuous and past simple in a story.', 'I can use connectors and feelings.'],
      checklist=['I wrote about all three scenes, in order.', 'I used the past simple and the past continuous correctly.', 'I used at least one connector (<i>when, while, because, so</i>).', 'I included a feeling or an adverb.', 'I wrote at least 35 words and checked spelling.'], pre=SC)

# ------------------------------------------------------------------ 6.6  KET-style checkpoint
RTK = reading("Two years ago, my sister and I decided to go camping for the first time. We'd never done anything like it before, so we were both a bit nervous. While we were putting up the tent, it started raining heavily — we hadn't even finished, and everything was already wet!",
              "We didn't have a plan B, so we just laughed about it and finished as fast as we could. That night, we were lying in the tent, listening to the rain, when we heard a strange noise outside. It turned out to be a curious fox looking for food near our bags! We were scared at first, but it quickly ran away when my sister shouted.",
              "The next morning, the sun was shining and the whole forest looked beautiful. Despite the rain and the fox, it became one of our favourite trips ever, and we've been camping together every summer since then.", head='An Unexpected Adventure')
sheet(P + '06-review-module-6-checkpoint-a2', *MOD, 'A2 Checkpoint', 'A2 Checkpoint — KET-style Review', 6,
      'This is the <strong>A2 Checkpoint</strong>, in the style of the Cambridge KET (A2 Key). It covers the whole level. Do it in one go, without the lessons, then check your score: <strong>70% or more means you are ready for B1</strong>.', [
    circle('Part 1 — Multiple-choice cloze (grammar of the whole of A2)', 'Choose the correct word for each gap.', [
        '(1) Last summer, I {go|went*|gone} to a small village for my holiday.', '(2) It {is|was*|were} much quieter than my hometown.', "(3) Actually, it was {quiet|quieter|the quietest*} place I've ever visited.", '(4) I have never {go|went|been*} to such a peaceful place before.',
        '(5) One afternoon, while I {am|was*|were} walking near the river, it started to rain suddenly.', "(6) I {don't|didn't*|haven't} have an umbrella, so I got completely wet!", '(7) A friendly woman {invite|invited*|inviting} me into her house for tea.',
        "(8) You {must|should*|have to} visit that village if you ever get the chance.", '(9) Next year, I {will|am going*|would} to go back with my family.', '(10) I {am|was*|were} so relaxed on that whole trip.'], cols=1, stage='Grammar'),
    match('Part 2 — Vocabulary', 'Draw a line from each word to its definition.', [
        ('graduate', 'To finish university.'), ('valley', 'Low land between two hills.'), ('boarding pass', 'Document you show to get on a plane.'), ('painkiller', 'Medicine that reduces pain.'),
        ('charger', 'Device used to charge a battery.'), ('embarrassed', 'Feeling of shame after a mistake in public.'), ('quietly', 'Without making noise.'), ('should', 'Modal verb used to give advice.')], stage='Vocabulary'),
    mcq('Part 3 — Reading', 'Read the text. Circle A, B or C.', [
        ('Had they been camping before?', ['Yes, many times', 'No, it was their first time', "Doesn't say"], 1), ('What were they doing when it started raining?', ['Sleeping', 'Putting up the tent', 'Cooking dinner'], 1),
        ('What made the strange noise at night?', ['A fox', 'The rain', 'Another camper'], 0), ('How do the sisters feel about the trip now?', ['They regret it', "It's one of their favourite trips", 'They never want to go camping again'], 1)], cols=1, stage='Reading', pre=RTK),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('I have been to Rome in 2019.', 'I went to Rome in 2019.'), ("You don't must smoke here.", "You mustn't smoke here."), ('I go to travel to Peru.', 'I am going to travel to Peru.'), ('She is taller that me.', 'She is taller than me.'),
        ('I have two luggages.', 'I have two bags / some luggage.'), ('He said me the truth.', 'He told me the truth.')], stage='Mixed review'),
    fill('Verbs in context', 'Complete with the correct tense of the verb in brackets.', [
        'Yesterday, while I [was walking] (walk) home, I [met] (meet) an old friend.', 'I think it [will be] (be) a great trip.', 'Have you ever [eaten] (eat) sushi?', 'She [didn\'t go] (not / go) to school last Friday.',
        'He is [taller] (tall) than his brother.', 'We [are meeting] (meet) at six tomorrow — it\'s arranged.'], long=True),
    order('Order the words', None, [
        ('ever / been / you / Have / to / Spain / ?', 'Have you ever been to Spain?'), ('have / to / early / get / up / We', 'We have to get up early.'), ('should / more / sleep / You', 'You should sleep more.'),
        ('rained / When / we / was / it / left', 'It was raining when we left.'), ('quietest / the / It / is / place', 'It is the quietest place.')]),
    write('Part 4 — Guided writing', 'Write about a trip or outing that didn\'t go as planned (50–60 words). Use the past simple, the past continuous and at least one connector (<i>because, so, while, when</i>).', 9,
          "Last month, my friends and I went to the beach for the day. We were relaxing on the sand when it suddenly started to storm, so we had to run to the car. Because we had forgotten an umbrella, we got completely soaked! We ended up laughing about it all evening instead.", 12),
], cando=['I can use the main A2 grammar: past, present perfect, comparatives, future forms, modals.', 'I can understand short texts and signs.', 'I can write a short story, email or note.'])
