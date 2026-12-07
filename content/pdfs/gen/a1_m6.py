import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../../scripts'))
from ws import *

I = "The exercises get harder step by step. Do them <strong>without</strong> looking at the lesson, then check the answer key and write your score in each box."
MOD = ('A1', 6, 'Now &amp; Then')
P = 'a1/m6/'
TRAPS = '<strong>Watch out!</strong> '

# ------------------------------------------------------------------ 6.1
sheet(P + '01-grammar-present-continuous', *MOD, 'Grammar', 'Present Continuous vs Present Simple', 1, I, [
    fill('-ing spelling', 'Write the <i>-ing</i> form.', [
        'make → [making]', 'sit → [sitting]', 'talk → [talking]', 'lie → [lying]', 'drive → [driving]', 'stop → [stopping]', 'wear → [wearing]', 'begin → [beginning]'], cols=2, stage='Warm-up',
         tip='<strong>Spelling:</strong> drop the silent <i>-e</i> (<i>make → making</i>); double the last consonant in short stressed verbs (<i>sit → sitting</i>); <i>ie → ying</i> (<i>lie → lying</i>).'),
    fill('Describe the picture', 'Imagine a photo of a park. Complete the sentences with the present continuous.', [
        'A boy [is playing] (play) football.', 'Two women [are talking] (talk) on a bench.', 'A dog [is running] (run) after a ball.', 'It [isn\'t raining] (not / rain) — the sun is shining.',
        'Two children [are eating] (eat) ice cream.', 'I [am taking] (take) photos of the park.'], long=True),
    circle('Simple or continuous?', 'Choose the correct form.', [
        'I usually {walk*|am walking} to work.', 'Today I {drive|am driving*} because it\'s raining.', 'Look! It {snows|is snowing*}!', 'She {works*|is working} in a bank.',
        "She {doesn't work|isn't working*} today — she's on holiday.", 'Listen! They {sing|are singing*}.', 'We always {have*|are having} lunch at 2.', 'What {do you do|are you doing*} right now?'], stage='Practice'),
    match('Time words', 'Draw a line from each time expression to the tense it usually goes with.', [
        ('now', 'present continuous'), ('always', 'present simple'), ('at the moment', 'present continuous'), ('every day', 'present simple'),
        ('today (right now)', 'present continuous'), ('on Sundays', 'present simple')]),
    cloze('Right now…', 'Complete with the present simple or present continuous.', [
        'Right now, I [am sitting] (sit) in the garden and I [am reading] (read) a good book. I usually [read] (read) in the evening, but today it\'s a beautiful afternoon, so I [am not waiting] (not / wait) until tonight!']),
    order('Order the words', None, [
        ('is / now / What / doing / he / ?', 'What is he doing now?'), ("raining / It / isn't", "It isn't raining."), ('are / the / They / playing / in / garden', 'They are playing in the garden.'),
        ('Are / listening / you / ?', 'Are you listening?'), ('wearing / is / a / She / red / dress', 'She is wearing a red dress.')], stage='Challenge'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('I am wait for the bus.', 'I am waiting for the bus.'), ('She is work today.', 'She is working today.'), ('What you are doing?', 'What are you doing?'), ('I am going always to school by bus.', 'I always go to school by bus.'),
        ('He is knowing the answer.', 'He knows the answer.'), ('They no are playing.', "They aren't playing.")],
            tip=TRAPS + '<i>be</i> + <i>verb-ing</i> (both parts needed). For habits use the present simple. Some verbs (<i>know, like, have</i>) usually don\'t take <i>-ing</i>.'),
    write('Now and every day', 'Write 5 sentences: 3 about what you usually do and 2 about what you\'re doing right now.', 5,
          "I usually get up at seven. I always have breakfast with my family. I never watch TV in the morning. Right now I'm sitting in my room. I'm doing my English homework.", 8),
], cando=['I can make the present continuous (<i>am / is / are + -ing</i>).', 'I can choose between present simple (habits) and present continuous (now).', 'I can spell <i>-ing</i> forms.'])

# ------------------------------------------------------------------ 6.2
sheet(P + '02-grammar-was-were', *MOD, 'Grammar', 'was / were &amp; there was / were', 2, I, [
    fill('was or were?', None, [
        'I [was] at home yesterday.', 'They [were] at the cinema last night.', 'She [wasn\'t] happy about the news. (not)', '[Were] you at the party on Saturday?',
        'We [were] tired after the trip.', 'The film [was] very good.'], stage='Warm-up'),
    fill('there was / there were', 'Complete with <i>there was, there wasn\'t, there were</i> or <i>there weren\'t</i>.', [
        '[There were] a lot of people at the concert.', '[There wasn\'t] any milk in the fridge this morning.', '[There was] an old castle in that town years ago.',
        '[There were] two dogs in the garden yesterday.', '[There weren\'t] any seats on the bus.', '[There was] a storm last night.'], long=True),
    match('Present → past', 'Draw a line from each present form to its past form.', [
        ('am / is', 'was'), ('are', 'were'), ('is not', 'was not (wasn\'t)'), ('are not', 'were not (weren\'t)'), ('there is', 'there was'), ('there are', 'there were')], stage='Practice'),
    rewrite('Say it about yesterday', 'Rewrite each sentence about <u>yesterday</u>.', [
        ('There is a storm today.', 'There was a storm yesterday.'), ('I am busy today.', 'I was busy yesterday.'), ('They are at school today.', 'They were at school yesterday.'),
        ("She isn't at work today.", "She wasn't at work yesterday."), ('Are you tired today?', 'Were you tired yesterday?'), ("There aren't any shops open today.", "There weren't any shops open yesterday.")]),
    circle('Short answers', 'Circle the correct short answer.', [
        'Were you at home yesterday? — Yes, I {was*|were}.', 'Was it cold? — No, it {wasn\'t*|weren\'t}.', 'Were they happy? — Yes, they {was|were*}.', 'Was she a student? — No, she {wasn\'t*|weren\'t}.',
        'Were we late? — No, we {wasn\'t|weren\'t*}.', 'Was there a bank? — Yes, there {was*|were}.']),
    rewrite('Questions about yesterday', 'Write a question with <i>was / were</i> for each prompt, then answer it about <u>you</u>.', [
        ('(you / at home last night)', 'Were you at home last night?'), ('(the weather / good yesterday)', 'Was the weather good yesterday?'), ('(your friends / at school on Monday)', 'Were your friends at school on Monday?'),
        ('(there / a test last week)', 'Was there a test last week?')], arrow=' → ', stage='Challenge'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('I were at home yesterday.', 'I was at home yesterday.'), ('They was happy.', 'They were happy.'), ('Was you at the party?', 'Were you at the party?'), ("There was two dogs.", 'There were two dogs.'),
        ('She no was there.', "She wasn't there."), ('Yesterday is a very good day.', 'Yesterday was a very good day.')], tip=TRAPS + '<i>I / he / she / it → was</i>; <i>you / we / they → were</i>. After <i>there</i> the verb agrees with what follows: <i>there was a dog</i>, <i>there were two dogs</i>.'),
    write('Yesterday', 'Write 5 sentences about yesterday: where you were, the weather, how you felt, what there was.', 5,
          "Yesterday I was at home all morning. The weather was terrible: there was a storm. In the afternoon I was at my friend's house. We were happy because there was pizza! In the evening I was tired.", 8),
], cando=['I can use <i>was / were</i> in positive, negative and questions.', 'I can use <i>there was / there were</i>.', 'I can change present sentences into the past.'])

# ------------------------------------------------------------------ 6.3
sheet(P + '03-vocabulary-clothes-weather', *MOD, 'Vocabulary', 'Clothes, Weather &amp; Seasons', 3, I, [
    cloze('Describe the outfit', 'Complete the description with words from the box.', [
        'Today Marco is wearing blue [jeans] and a white [T-shirt]. Because it\'s cold, he\'s also wearing a warm [jacket], a red [scarf] around his neck, and brown [boots] on his feet.'],
          bank='jacket · jeans · scarf · boots · T-shirt', stage='Warm-up'),
    match('Weather and activity', 'Draw a line from each weather to a good activity.', [
        ("It's sunny.", 'Go to the beach.'), ("It's raining.", 'Stay inside with a book.'), ("It's snowing.", 'Build a snowman.'), ("It's windy.", 'Fly a kite.'),
        ("It's very hot.", 'Have an ice cream.'), ("It's cold.", 'Wear a coat and a scarf.')]),
    sort('Clothes or weather?', 'Write each word in the correct column.', None, {
        'Clothes': ['jumper', 'trousers', 'dress', 'hat'], 'Weather': ['windy', 'cloudy', 'foggy', 'sunny'], 'Seasons': ['spring', 'summer', 'autumn', 'winter']}, stage='Practice'),
    cross('Seasons crossword', 'Complete the crossword.', [('SUMMER', 4, 0, 'A'), ('SPRING', 4, 0, 'D'), ('AUTUMN', 0, 2, 'D'), ('RAIN', 4, 5, 'D')],
          {'SUMMER': 'The hottest season of the year.', 'RAIN': 'Water that falls from the sky.', 'AUTUMN': 'The season when the leaves fall.', 'SPRING': 'The season after winter, when flowers grow.'}),
    circle('Odd one out', 'Circle the word that doesn\'t belong.', [
        '{jeans|trousers|skirt|rain*}', '{sunny|windy|cold|scarf*}', '{summer|winter|boots*|autumn}', '{coat|jacket|jumper|snow*}', '{hat|gloves|scarf|foggy*}', '{T-shirt|shoes|boots|summer*}'], sep=' — '),
    rewrite('What\'s the weather like?', 'Look at the words and write a sentence about the weather.', [
        ('(sun / hot)', "It's sunny and hot."), ('(rain / cold)', "It's raining and it's cold."), ('(snow / winter)', "It's snowing. It's winter."), ('(wind / cloudy)', "It's windy and cloudy."),
        ('(fog / cold)', "It's foggy and cold.")], arrow=' → ', stage='Challenge'),
    fill('Wear or carry?', 'Complete with <i>wear</i> / <i>wearing</i> or <i>carry</i> / <i>carrying</i>.', [
        'It\'s cold, so I\'m [wearing] a coat.', 'She [carries] her books in a big bag.', 'He\'s [wearing] a white shirt today.', 'I always [wear] a hat in summer.',
        'Why are you [carrying] that heavy box?', 'They\'re [wearing] jeans and T-shirts.'], bank='wearing · carries · carrying · wear'),
    write('Your seasons', 'Write 5 sentences: your favourite season, what the weather is like and what you wear.', 5,
          'My favourite season is autumn. In autumn it is often cloudy and windy, but it isn\'t very cold. I wear jeans, a jumper and boots. In winter I wear a coat and a scarf. I never wear a hat.', 8),
], cando=['I can name clothes and say what people are wearing.', 'I can describe the weather and the seasons.', 'I can use <i>wear</i> (not <i>carry</i>) for clothes.'])

# ------------------------------------------------------------------ 6.4
RT = reading("Greetings from the mountains! I'm having a wonderful holiday here with my family. Right now, I'm sitting on the balcony and looking at the snow on the peaks — it's beautiful!",
             "Yesterday was amazing. There was a lot of snow, so we went skiing all morning. In the afternoon, we were too tired to do anything, so we just relaxed by the fire. The weather here is very cold, so I'm wearing three jumpers and a big coat!",
             "I hope you're having a great week too. See you soon!", '<strong>Love,<br>Marta</strong>', head='Dear Sofia,')
sheet(P + '04-reading-postcard', *MOD, 'Reading', 'A Postcard from the Mountains', 4,
      'Read the postcard <strong>once</strong>. Watch for time words (<i>now, yesterday</i>) and verb forms to know when things happen. Then do the exercises.', [
    mcq('Choose the correct answer', 'Circle A, B or C.', [
        ('What is Marta doing right now?', ['Skiing', 'Sitting on the balcony', 'Sleeping'], 1), ('What did the family do yesterday morning?', ['They went skiing', 'They relaxed by the fire', 'They wrote postcards'], 0),
        ('How does Marta describe the weather?', ['Warm', 'Rainy', 'Very cold'], 2), ('Where is Marta?', ['At the beach', 'In the mountains', 'In a city'], 1),
        ('Why did they relax by the fire in the afternoon?', ['It was raining', 'They were too tired', 'They were hungry'], 1)], cols=1, stage='Understanding'),
    tf('True or False?', None, [
        ('Marta is on holiday alone.', False, 'with her family'), ('There was a lot of snow yesterday.', True, None), ('Marta is wearing light summer clothes.', False, 'three jumpers and a big coat'),
        ('They skied all morning yesterday.', True, None), ('Marta is sitting on the balcony.', True, None), ('The family relaxed by the fire in the afternoon.', True, None)]),
    rewrite('Find the tense', 'Find one example of each tense in the postcard.', [
        ('Present continuous →', "I'm having / I'm sitting / looking / I'm wearing"), ('Past simple of <i>be</i> →', 'was / were (Yesterday was amazing. / we were too tired)'),
        ('Past simple (regular or irregular verb) →', 'went skiing / relaxed'), ('Present simple of <i>be</i> →', 'is (The weather here is very cold)')], arrow=' ', stage='Using the language'),
    rewrite('Answer the questions', 'Write full sentences.', [
        ('Who is Marta with?', "She's with her family."), ('What is Marta looking at?', "She's looking at the snow on the peaks."), ('What was the weather like yesterday?', 'There was a lot of snow.'),
        ('What is Marta wearing?', "She's wearing three jumpers and a big coat."), ('Is she having a good time?', 'Yes, she is.')]),
    cloze('Summary', 'Complete the summary with words from the box.', [
        'Marta [is] on holiday in the [mountains] with her family. Right now she [is] sitting on the balcony. Yesterday there [was] a lot of snow, so they [went] skiing in the morning. In the afternoon they were [tired], so they relaxed. The weather is very [cold].'],
          bank='is · mountains · is · was · went · tired · cold'),
    match('Match the beginnings and endings', None, [
        ('Marta is sitting', 'on the balcony.'), ('There was a lot of', 'snow yesterday.'), ('The family went', 'skiing all morning.'), ('In the afternoon they', 'relaxed by the fire.'), ('Marta is wearing', 'three jumpers and a big coat.')]),
    write('Reply to Marta', 'Write a short reply (4–5 sentences) to Marta. Say where you are now, what you are doing, and what you did yesterday.', 5,
          "Dear Marta, Thanks for your postcard! I'm at home now and I'm watching TV. The weather isn't good: it's raining. Yesterday I was at my friend's house and we played cards. See you soon! Sofia", 8),
], cando=['I can understand a short postcard with present and past.', 'I can find specific information and answer questions.', 'I can write a short reply using the postcard as a model.'], pre=RT)

# ------------------------------------------------------------------ 6.5
sheet(P + '05-writing-postcard', *MOD, 'Writing', 'Write a Postcard', 5,
      'Today you write a postcard. Learn its parts, practise the language, plan, and write.', [
    raw('Order the parts', 'Put the parts of a postcard in the correct order, 1 to 4.',
        '<ol class="items" style="list-style:none;padding-left:0"><li>( &nbsp; ) Closing (<i>See you soon! / Love,</i>)</li><li>( &nbsp; ) Greeting (<i>Dear… / Hi…</i>)</li><li>( &nbsp; ) Signature (your name)</li><li>( &nbsp; ) News about the holiday (weather, activities, feelings)</li></ol>',
        'From top to bottom: 3, 1, 4, 2. (Greeting → News → Closing → Signature)', 4, stage='Warm-up'),
    fill('Present or past?', 'Complete with the present continuous (now) or <i>was / were / went</i> (yesterday).', [
        'Right now I [am sitting] (sit) on the beach.', 'Yesterday the weather [was] great.', 'We [are having] (have) a wonderful time.', 'Yesterday we [went] to the market.',
        'There [were] a lot of people on the beach.', 'My brother [is swimming] (swim) in the sea now.'], long=True),
    order('Order the words', None, [
        ('here / having / a / We / great / are / time', 'We are having a great time here.'), ('is / The / sunny / weather / very', 'The weather is very sunny.'),
        ('beach / went / We / the / to / yesterday', 'We went to the beach yesterday.'), ('you / soon / See', 'See you soon!'), ('are / you / hope / I / well', 'I hope you are well.')], stage='Practice'),
    circle('Postcard phrases', 'Circle the best phrase.', [
        '{Dear*|Querida} Sofia,', 'I\'m having a {wonderful*|wonderfully} holiday.', 'The weather {is*|are} beautiful.', 'Yesterday we {go|went*} to the museum.',
        '{See you soon*|See you yesterday}!', 'I {hope*|wish} you\'re having a great week.']),
    cloze('Complete the postcard', 'Complete the postcard with words from the box.', [
        'Hi Tom! Greetings from London! [It\'s] a bit cold and cloudy today, but we [are] having a great time. Right now I [am] sitting in a café. Yesterday we [went] to the museum and it [was] amazing. See you [soon]! Love, Anna'],
          bank='It\'s · are · am · went · was · soon'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('I am in holidays in Mallorca.', 'I am on holiday in Mallorca.'), ('Yesterday we are going to the beach.', 'Yesterday we went to the beach.'), ('The weather is very hot and sunny today yesterday.', 'The weather is very hot and sunny today.'),
        ('We are having good time.', 'We are having a good time.'), ('It was a lot of people.', 'There were a lot of people.'), ('Kisses, Marta', 'Love, Marta (in English we say <i>Love</i>)')],
            stage='Challenge', tip=TRAPS + 'English says <i>on holiday</i>, not <i>in holidays</i>. For yesterday use the past; for now use the present continuous.'),
    grid('Plan your postcard', 'Write notes (words, not sentences).', ['Question', 'Your notes'], [
        ['Where are you?', ''], ["What's the weather like?", ''], ['What are you doing right now?', ''], ['What did you do yesterday?', ''], ['Who are you writing to?', ''], ['How do you say goodbye?', '']], 'Personal answers.', 6),
    write('Write your postcard', 'Write a postcard of 40–50 words. Use the present continuous (now) and the past simple / <i>was-were</i> (yesterday).', 6,
          "Dear Sofia, Greetings from Mallorca! I'm having a great time. Right now I'm sitting on the beach and the weather is sunny and hot. Yesterday we went to the market and there were a lot of people. We were tired but happy. See you soon! Love, Marta", 10),
], cando=['I can structure a postcard (greeting, news, closing, signature).', 'I can use the present continuous for now and the past for yesterday.', 'I can write 40–50 words about my holiday.'],
      checklist=['I wrote a greeting (<i>Dear…,</i>) and a closing (<i>See you soon! Love,</i>).', 'I used the present continuous for what is happening now.', 'I used <i>was / were</i> or past verbs for yesterday.', 'I described the weather.', 'I wrote 40–50 words and checked spelling.'])

# ------------------------------------------------------------------ 6.6 (A1 checkpoint)
sheet(P + '06-review-module-6-checkpoint-a1', *MOD, 'General Review', 'A1 Checkpoint — Cambridge-style Review', 6,
      'This checkpoint covers the <strong>whole of A1</strong> in the style of the Cambridge A2 Key (KET) exam. Do it in about 60 minutes, without the lessons. Check the key at the end.', [
    raw('Multiple-choice cloze', 'Read the text and circle the correct word (A, B or C) for each gap. <i>(KET Reading, Part 5 style)</i>',
        '<div class="reading-text"><p>Hi! My name (1) ___ Elena and I (2) ___ from Italy. I (3) ___ got two brothers and a sister. We (4) ___ a big house with a garden — (5) ___ a swimming pool too! On weekdays, I (6) ___ up at seven o\'clock and I (7) ___ to work by bike. Right now, I (8) ___ my holidays at the beach. Yesterday the weather (9) ___ perfect, so we (10) ___ swimming all afternoon.</p></div>'
        '<table class="grid-table"><tr><th>#</th><th>A</th><th>B</th><th>C</th></tr><tr><td>1</td><td>am</td><td>is</td><td>are</td></tr><tr><td>2</td><td>am</td><td>is</td><td>are</td></tr><tr><td>3</td><td>have</td><td>has</td><td>haven\'t</td></tr>'
        '<tr><td>4</td><td>have got</td><td>has got</td><td>are got</td></tr><tr><td>5</td><td>there is</td><td>there are</td><td>it is</td></tr><tr><td>6</td><td>gets</td><td>get</td><td>getting</td></tr><tr><td>7</td><td>go</td><td>goes</td><td>going</td></tr>'
        '<tr><td>8</td><td>am enjoying</td><td>enjoy</td><td>enjoys</td></tr><tr><td>9</td><td>is</td><td>was</td><td>were</td></tr><tr><td>10</td><td>go</td><td>goes</td><td>went</td></tr></table>',
        ['B (is)', 'A (am)', 'A (have got)', 'A (have got)', 'A (there is)', 'B (get)', 'A (go)', 'A (am enjoying)', 'B (was)', 'C (went)'], 10, stage='Grammar'),
    cloze('Open cloze', 'Write ONE word in each gap. <i>(KET Reading, Part 6 style)</i>', [
        'My brother and I [are] very different. He [likes] football, but I [don\'t] like sport. He [has] got a lot of friends and he [is] always happy. [Yesterday] he played in a match and [there] were a lot of people. I stayed at home and [did] my homework. Would you [like] to meet him?'], bank=None),
    match('Vocabulary matching', 'Match each word on the left with the correct definition on the right.', [
        ('nephew', "Your brother's or sister's son."), ('bakery', 'You buy bread here.'), ('nurse', 'Works in a hospital.'), ('scarf', 'You wear it around your neck.'),
        ('uncountable', 'A word like <i>water</i> or <i>rice</i>.'), ('imperative', 'A command, like "Sit down."'), ('always', '100 % of the time.'), ('that', 'Used to point at something far away.')], stage='Vocabulary'),
    mcq('Reading: A Weekend in the Countryside', 'Read the text and circle A, B or C.', [
        ('Where did the family go last weekend?', ['To the beach', 'To a farm', 'To the city'], 1), ('What time were they up on Saturday?', ['6:00', '7:00', '8:00'], 0),
        ('What did they do on Saturday afternoon?', ['Went for a walk', 'Helped with the animals', 'Played cards'], 2), ('How did they feel on Sunday night?', ['Tired but happy', 'Bored', 'Hungry'], 0),
        ('What is the name of the dog?', ['Rex', 'Max', 'Bobby'], 0)], cols=1, stage='Reading',
        pre=reading("Last weekend, my family and I went to my grandparents' farm. There isn't a lot to do there — no shops, no cinema — but we love it. On Saturday morning, we were up at six o'clock to help with the animals. My grandfather has got chickens, three cows and a very old dog called Rex.",
                    "In the afternoon, it started raining, so we stayed inside and played cards. My grandmother cooked a huge dinner for everyone. On Sunday, the weather was better, so we went for a long walk near the river. We were tired but happy when we got home on Sunday night.", head='A Weekend in the Countryside')),
    dialog('Complete the conversation', 'Complete the conversation. Write ONE word in each gap. <i>(KET Reading, Part 4 style)</i>', [
        ('A', 'Hello! What [is] your name?'), ('B', 'My name [is] Pablo. I\'m from Spain. And you?'), ('A', 'I\'m Sara. I [am] from Canada. Would you [like] a coffee?'),
        ('B', 'Yes, please. [How] much is it?'), ('A', 'It\'s two euros. Can you [pay] for the coffees?')]),
    rewrite('Make the question', 'Write a question for the part in brackets.', [
        ('She works in a bank. (Where…?)', 'Where does she work?'), ('They are from Japan. (Where…?)', 'Where are they from?'), ('He has got two sisters. (How many…?)', 'How many sisters has he got?'),
        ('I get up at seven. (What time…?)', 'What time do you get up?'), ("It's raining. (What … like?)", "What's the weather like?")], arrow=' →<br>'),
        rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('I have 25 years.', "I'm 25 (years old)."), ('She work in a hospital.', 'She works in a hospital.'), ('Is a nice day.', "It's a nice day."), ('Yesterday I am at home.', 'Yesterday I was at home.'),
        ("I don't never eat meat.", 'I never eat meat.'), ('There are a book on the table.', 'There is a book on the table.')]),
    write('Guided writing', 'Write about a recent weekend (40–50 words). Include: where you went, the weather, one thing you did, and how you felt. <i>(KET Writing, Part 7 style)</i>', 6,
          "Last weekend I went to the beach with my friends. The weather was sunny and hot. We swam in the sea and we played volleyball. In the evening we had pizza at a restaurant. I was very tired but happy.", 10),
], cando=['I can use the main A1 grammar: <i>to be, have got, there is / are, present simple, present continuous, was / were</i>.', 'I can use A1 vocabulary: family, home, food, daily life, clothes and weather.', 'I can read short texts and write a short message or description.'])
