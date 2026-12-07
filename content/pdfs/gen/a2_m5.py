import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../../scripts'))
from ws import *

I = "The exercises get harder step by step. Do them <strong>without</strong> looking at the lesson, then check the answer key and write your score in each box."
MOD = ('A2', 5, 'Experiences')
P = 'a2/m5/'
TRAPS = '<strong>Watch out!</strong> '

# ------------------------------------------------------------------ 5.1
sheet(P + '01-grammar-present-perfect-ever-never', *MOD, 'Grammar', 'Present Perfect + ever / never, been vs gone', 1, I, [
    grid('Past participles', 'Complete the table with the past participle.', ['Base form', 'Past participle'], [
        ['see', ''], ['eat', ''], ['go', ''], ['be', ''], ['do', ''], ['try', ''], ['take', ''], ['write', '']],
         ['see → seen', 'eat → eaten', 'go → gone / been', 'be → been', 'do → done', 'try → tried', 'take → taken', 'write → written'], 8, stage='Warm-up',
         tip='<strong>have / has + past participle</strong> = life experience, no date: <i>I\'ve been to Rome.</i> With a date we use the past simple: <i>I went to Rome in 2019.</i>'),
    fill('Have you ever…?', 'Complete the questions and short answers with <i>have / has</i> and the verb in brackets.', [
        '[Have] you ever [tried] (try) sushi?  Yes, I [have].', '[Have] you ever [visited] (visit) another continent?  No, I [haven\'t].', '[Has] she ever [lost] (lose) her phone?  Yes, she [has].',
        '[Have] they ever [seen] (see) snow?  No, they [haven\'t].', '[Has] he ever [driven] (drive) a truck?  No, he [hasn\'t].'], long=True),
    circle('been or gone?', 'Choose the correct word.', [
        "She's {been*|gone} to Japan twice — she loves it there.", "Where's Marco? He's {been|gone*} to the shop, he'll be back soon.", 'Have you ever {been*|gone} to a music festival?',
        "They've {been|gone*} to the airport — their flight is in an hour.", "I've never {been*|gone} to Australia.", "Ana isn't here. She's {been|gone*} home."], stage='Practice',
           ),
    match('Match the experience', 'Draw a line from each question to the best answer.', [
        ('Have you ever eaten snails?', "No, I've never tried them."), ('Have you ever been to London?', "Yes, I've been twice."), ('Has she ever met a famous person?', "Yes, she's met a singer."),
        ('Have they ever lost their luggage?', "No, they haven't."), ('Have you ever broken a bone?', "Yes, I broke my arm — I've never forgotten it!")]),
    rewrite('Write about yourself', 'Write a sentence with <i>I\'ve never…</i> or <i>I\'ve…</i> using the words.', [
        ('(never / eat / octopus)', "I've never eaten octopus."), ('(be / to Italy)', "I've been to Italy."), ('(never / ride / a horse)', "I've never ridden a horse."),
        ('(see / a lion)', "I've seen a lion."), ('(never / fly / in a helicopter)', "I've never flown in a helicopter.")], arrow=' → ', stage='Challenge'),
    order('Order the words', None, [
        ('ever / you / Have / been / abroad / ?', 'Have you ever been abroad?'), ("never / I've / that / seen / film", "I've never seen that film."), ('has / been / She / Rome / to / twice', 'She has been to Rome twice.'),
        ("haven't / We / yet / eaten", "We haven't eaten yet."), ('ever / Has / he / lost / phone / his / ?', 'Has he ever lost his phone?')]),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('Have you ever went to Italy?', 'Have you ever been to Italy?'), ("I have never see snow.", "I've never seen snow."), ('She has went to Peru twice.', 'She has been to Peru twice.'),
        ('I am in Madrid since 2020.', 'I have been in Madrid since 2020.'), ('Did you ever try sushi?', 'Have you ever tried sushi?'), ("He haven't visited Rome.", "He hasn't visited Rome.")],
            tip=TRAPS + '<i>been</i> = went and came back; <i>gone</i> = went and is still there. After <i>have</i> use the <strong>participle</strong> (<i>seen, been, done</i>), not the past (<i>saw, went</i>).'),
    write('Your life', 'Write 5 true sentences about your experiences. Use <i>I\'ve</i> and <i>I\'ve never</i>.', 5,
          "I've been to France and Italy. I've never been to Asia. I've eaten sushi, but I've never tried octopus. I've seen a lot of famous films. I've never ridden a horse.", 8),
], cando=['I can ask and talk about life experiences.', 'I can use <i>ever</i> and <i>never</i>.', 'I can tell <i>been</i> from <i>gone</i>.'])

# ------------------------------------------------------------------ 5.2
sheet(P + '02-grammar-present-perfect-vs-past-simple', *MOD, 'Grammar', 'Present Perfect vs Past Simple', 2, I, [
    circle('Choose the correct tense', 'Look at the time marker for clues.', [
        'I {have visited|visited*} Paris in 2019.', 'She {has never eaten*|never ate} octopus.', "We've {already seen*|already saw} that film — let's watch another one.", 'They {moved*|have moved} to this city three years ago.',
        'I {have lost|lost*} my keys yesterday.', 'He {has broken*|broke} his arm — he can\'t write now.'], stage='Warm-up',
           tip='<strong>Present perfect</strong> = experience / result, no finished time: <i>I\'ve been to Rome.</i> <strong>Past simple</strong> = finished time (<i>yesterday, in 2019, last year, ago</i>): <i>I went to Rome last year.</i>'),
    cloze('Complete the dialogue', 'Use the present perfect or the past simple.', [
        'A: [Have] you ever [been] (be) to Italy? B: Yes, I [went] (go) there last year. I [visited] (visit) Rome and Florence. A: [Have] you ever [tried] (try) real Italian pizza? B: Of course! I [ate] (eat) pizza three times when I was there.'], ),
    match('Time markers', 'Draw a line from each time marker to the tense you use with it.', [
        ('yesterday', 'past simple'), ('ever', 'present perfect'), ('in 2018', 'past simple'), ('never', 'present perfect'), ('last week', 'past simple'), ('already / yet', 'present perfect'), ('three years ago', 'past simple')], stage='Practice'),
    rewrite('Correct the mistake', 'Each sentence has one mistake. Write the correct sentence.', [
        ('I have seen that film last week.', 'I saw that film last week.'), ('She has been to London in 2018.', 'She went to London in 2018.'), ('Did you ever try Thai food?', 'Have you ever tried Thai food?'),
        ('We have moved here two years ago.', 'We moved here two years ago.'), ('When have you arrived?', 'When did you arrive?')], arrow=' →<br>'),
    fill('Present perfect → detail', 'First sentence = present perfect. Second sentence = past simple.', [
        'I [have been] (be) to Japan. I [went] (go) there in 2022.', 'She [has met] (meet) a famous actor. She [met] (meet) him at a party.', 'We [have seen] (see) that film. We [saw] (see) it last Saturday.',
        'They [have lost] (lose) their luggage. They [lost] (lose) it at the airport.'], long=True, stage='Challenge'),
    order('Order the words', None, [
        ('Have / ever / you / eaten / sushi / ?', 'Have you ever eaten sushi?'), ('I / it / last / ate / summer', 'I ate it last summer.'), ('has / She / twice / been / there', 'She has been there twice.'),
        ('did / you / When / go / ?', 'When did you go?'), ('never / been / I / have / there', 'I have never been there.')]),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('I have been to Rome in 2019.', 'I went to Rome in 2019.'), ('Did you ever see a ghost?', 'Have you ever seen a ghost?'), ("I haven't gone to London yesterday.", "I didn't go to London yesterday."), ('She has called me two hours ago.', 'She called me two hours ago.'),
        ('Have you saw this film?', 'Have you seen this film?'), ('I have lived here since three years.', 'I have lived here for three years.')], tip=TRAPS + 'In Spanish <i>he estado en Roma</i> and <i>estuve en Roma en 2019</i> are both common. In English: <strong>finished time → past simple</strong>.'),
    write('Your experiences', 'Write 2 sentences: one general experience (present perfect) and one specific past event (past simple).', 4,
          "I've visited many cities in Europe. I went to Lisbon last summer and it was beautiful. I've never been to Asia. I tried sushi for the first time two years ago.", 8),
], cando=['I can choose between present perfect and past simple.', 'I can use time markers correctly.', 'I can talk about experiences and then give details.'])

# ------------------------------------------------------------------ 5.3
sheet(P + '03-vocabulary-transport-tech', *MOD, 'Vocabulary', 'Transport &amp; Everyday Technology', 3, I, [
    match('Transport and description', 'Draw a line from each word to its description.', [
        ('ferry', 'A boat that carries passengers and vehicles.'), ('underground', 'A train that runs below the city.'), ('motorbike', 'A two-wheeled vehicle with an engine.'), ('coach', 'A long-distance bus.'),
        ('tram', 'An electric vehicle that runs on rails in the street.'), ('taxi', 'A car with a driver you pay.')], stage='Warm-up'),
    fill('Phrasal verbs: technology', 'Complete with <i>turn on, turn off, plug in</i> or <i>charge</i>.', [
        'Can you [turn on] the lights? It\'s too dark.', 'My phone battery is low — I need to [charge] it.', '[Turn off] the laptop before you leave — save the battery.', 'You need to [plug in] the TV first.',
        'Please [turn off] your phone in the cinema.', 'I can\'t [turn on] my computer — the battery is dead.'], long=True, bank='turn on · turn off · plug in · charge'),
    wordsearch('Transport word search', 'Find the words in the grid.', ['ferry', 'coach', 'tram', 'taxi', 'subway', 'charger', 'laptop', 'train'], size=12, stage='Practice'),
    cross('Tech crossword', 'Complete the crossword.', [('CHARGER', 0, 0, 'A'), ('COACH', 0, 0, 'D'), ('AIRPORT', 0, 2, 'D'), ('GADGET', 0, 4, 'D'), ('ROAD', 0, 6, 'D')],
          {'CHARGER': 'You use it to give power to your phone.', 'COACH': 'A long-distance bus.', 'AIRPORT': 'You go there to catch a plane.', 'GADGET': 'A small useful machine, like a phone.', 'ROAD': 'Cars and buses drive on it.'}),
    sort('Odd one out', 'Write each word in the correct column.', None, {'Transport': ['ferry', 'coach', 'underground', 'motorbike'], 'Technology': ['charger', 'laptop', 'headphones', 'socket']}),
    dialog('Have you ever…?', 'Complete each question with the correct past participle.', [
        ('A', 'Have you ever [taken] (take) a night train?'), ('B', 'Yes, I have. I went from Madrid to Paris.'), ('A', 'Have you ever [lost] (lose) an important file on your computer?'), ('B', 'No, never. I always save everything.'),
        ('A', 'Have you ever [travelled] (travel) by ferry?'), ('B', 'Yes, twice — to Ibiza and to Morocco.')], stage='Challenge'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('I go to work with the bus.', 'I go to work by bus.'), ('Close the light.', 'Turn off the light.'), ('I need to charge my phone in the plug.', 'I need to plug in my phone.'),
        ('I took the subway in the hurry.', 'I took the subway in a hurry.'), ('I travel in train.', 'I travel by train.'), ('Put the music.', 'Turn on the music.')],
            tip=TRAPS + '<i>by</i> + transport (<i>by bus</i>); <i>turn on / off</i> = <i>encender / apagar</i>.'),
    write('How do you travel?', 'Write 5 sentences about how you travel and which technology you use every day.', 5,
          "I go to work by underground. I've never taken a ferry to work. I charge my phone every night. I turn off my laptop when I leave. I've never lost an important file.", 8),
], cando=['I can name common vehicles.', 'I can use phrasal verbs for technology.', 'I can ask about experiences with transport and technology.'])

# ------------------------------------------------------------------ 5.4
RT = reading("I've travelled to more than twenty countries, but three experiences stand out. First, I've never forgotten my first solo trip: I flew to Iceland alone when I was 19, and I was terrified — but by the end of the week, I felt braver than ever. Second, I've been to a lot of festivals, but nothing compares to the music festival I went to in Spain last year. I met people from all over the world, and we're still friends today. Third, I once got completely lost in Tokyo — I didn't speak any Japanese, and my phone battery died! A stranger walked me all the way to my hotel. I've never forgotten his kindness. I haven't been everywhere yet, but I've learned that the best experiences are usually the ones you don't plan.", head="My Travel Blog — Unforgettable Moments")
sheet(P + '04-reading-experiences-blog', *MOD, 'Reading', 'Experiences I\'ll Never Forget', 4,
      'Read the blog post. Notice how the writer <strong>opens with the present perfect</strong> (general experience) and <strong>gives details in the past simple</strong>.', [
    mcq('Choose the correct answer', 'Circle A, B or C.', [
        ("How old was the writer on their first solo trip?", ['19', '20', "It doesn't say"], 0), ('Where did the writer get lost?', ['Iceland', 'Spain', 'Tokyo'], 2),
        ("What happened when the writer's phone battery died?", ['They found a map', 'A stranger helped them', 'They called a friend'], 1), ('How many countries has the writer visited?', ['About ten', 'More than twenty', 'Every country'], 1)], cols=1, stage='Understanding'),
    tf('True or False?', None, [
        ('The writer has travelled to more than twenty countries.', True, None), ('The writer spoke Japanese in Tokyo.', False, "didn't speak any Japanese"), ('The writer still keeps in touch with people from the festival.', True, None),
        ('The festival was in Iceland.', False, 'in Spain'), ('The writer has been everywhere.', False, "hasn't been everywhere yet")]),
    rewrite('Present perfect or past simple?', 'Find and copy one example of each from the text.', [
        ('Present perfect:', "e.g. I've travelled to more than twenty countries / I've never forgotten…"), ('Past simple:', 'e.g. I flew to Iceland alone / I once got completely lost in Tokyo')], arrow=' ', stage='Using the language'),
    fill('Verbs from the text', 'Write the past participle or past simple form.', [
        'fly → [flew] → [flown]', 'meet → [met] → [met]', 'get → [got] → [got / gotten]', 'forget → [forgot] → [forgotten]', 'be → [was/were] → [been]'], long=True),
    match('Find the word', 'Draw a line from each word in the text to its meaning.', [
        ('terrified', 'very afraid'), ('solo', 'alone'), ('stranger', 'a person you don\'t know'), ('lost', 'not knowing where you are'), ('kindness', 'being friendly and helpful')]),
    cloze('Summary', 'Complete the summary with words from the box.', [
        'The writer has [travelled] to more than twenty countries. The first solo trip was to [Iceland] when they were [19]. At a [festival] in Spain they met people from all over the world. In Tokyo they got [lost], but a [stranger] helped them.'],
          bank='travelled · Iceland · 19 · festival · lost · stranger'),
    rewrite('Your opinion', 'Answer in a full sentence.', [
        ('What is the best experience you have ever had?', 'The best experience I have ever had was my trip to the beach with my friends.'), ('Have you ever been lost in a new place?', "Yes, I have. I got lost in Madrid last year. / No, I haven't."),
        ('Who helped you the last time you had a problem?', 'My brother helped me.')], arrow=' →<br>'),
    write('Your blog post', 'Write 4–5 sentences about an experience you will never forget. Start with the present perfect and continue in the past simple.', 5,
          "I've done many things, but one experience stands out. Last summer I went camping with my friends. We got lost in the mountains, but we found a village and we slept there. I've never forgotten that night.", 8),
], cando=['I can understand a blog about personal experiences.', 'I can spot present perfect and past simple.', 'I can write a short blog post.'], pre=RT)

# ------------------------------------------------------------------ 5.5
MODEL = '<div class="reading-text"><p>Hi Sara,<br>How are you? I hope you\'re well! I\'ve got some great news: I\'ve been to a concert at last! I\'ve never been to a big festival before, so I was really excited. Last Saturday I went with my cousin and we danced all night. It was amazing, and I\'ve never felt so happy!<br>Write soon! Speak soon,<br>Marta</p></div>'
sheet(P + '05-writing-informal-email', *MOD, 'Writing', 'An Informal Email About an Experience', 5,
      'Today you write an informal email to a friend about an experience. Read the model first: it opens with the present perfect and tells the story in the past simple.', [
    circle('Email structure', 'Choose the correct option about an informal email.', [
        'It starts with {a greeting (Hi…)*|the closing (Write soon!)}.', 'After the greeting, we write {an opening line (How are you?)*|the whole story}.', 'The story includes {details and feelings*|only dates}.',
        'It ends with {a closing phrase (Speak soon,)*|a formal signature (Yours faithfully,)}.', 'In an informal email we {can use short forms (I\'ve, it\'s)*|never use short forms}.'], stage='Warm-up'),
    match('Useful phrases', 'Draw a line from each phrase to its function.', [
        ('How are you? / I hope you\'re well.', 'opening'), ("I've got some great news!", 'introduce the topic'), ('Last Saturday I went…', 'tell the story'), ('It was amazing!', 'give feelings'), ('Write soon! / Speak soon,', 'closing')]),
    fill('Complete the email', 'Complete with the correct form of the verb.', [
        'Hi Sara, I [have been] (be) to a concert at last! I [have never been] (never / be) to a big festival before. Last Saturday I [went] (go) with my cousin and we [danced] (dance) all night. It [was] (be) amazing!'], long=True, stage='Practice'),
    circle('Present perfect or past simple?', None, [
        "I've {never been*|never went} to a festival.", 'Last Saturday I {have gone|went*} there.', "I've {met*|meet} a lot of people.", 'We {have danced|danced*} all night.', 'It {was*|has been} amazing.', "I've {never felt*|never feel} so happy."]),
    rewrite('Make it more interesting', 'Add a feeling to each sentence using the adjective in brackets.', [
        ('I went to a concert. (amazing)', 'I went to a concert and it was amazing.'), ('I got lost in the city. (scared)', 'I got lost in the city and I was scared.'), ('We danced all night. (tired)', 'We danced all night and we were tired.'),
        ('I met a famous singer. (excited)', 'I met a famous singer and I was excited.')], arrow=' →<br>', stage='Challenge'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('I write you to tell you a news.', 'I\'m writing to tell you some news.'), ('Yesterday I have been to a concert.', 'Yesterday I went to a concert.'), ('Kisses, Marta', 'Love, Marta'),
        ('I have been very happy last weekend.', 'I was very happy last weekend.'), ("I'm waiting your answer.", "I'm waiting for your answer. / Write soon!"), ('Is the first time I go there.', "It's the first time I've been there.")]),
    grid('Plan your email', 'Complete your plan (words, not sentences).', ['Point', 'Your ideas'], [
        ['What experience?', ''], ['When did it happen?', ''], ['What happened? (2–3 events)', ''], ['How did you feel?', ''], ['Opening and closing phrases', '']], 'Personal answers.', 5),
    write('Write your email', 'Write an informal email (60–70 words) to a friend about an interesting experience. Use the present perfect and the past simple.', 8,
          "Hi Sara, How are you? I've got some great news: I've been to a concert at last! I've never been to a big festival before, so I was really excited. Last Saturday I went with my cousin and we danced all night. It was amazing, and I've never felt so happy! Have you ever been to one? Write soon! Marta", 10),
], cando=['I can write an informal email.', 'I can combine present perfect and past simple.', 'I can use feelings and details.'],
      checklist=['I used a greeting and an opening line.', 'I started with the present perfect and gave details in the past simple.', 'I included feelings (<i>It was amazing!</i>).', 'I used a closing phrase (<i>Write soon!</i>).', 'I wrote 60–70 words and checked spelling.'], pre=MODEL)

# ------------------------------------------------------------------ 5.6
sheet(P + '06-review-module-5', *MOD, 'General Review', 'Module 5 Review — Experiences', 6,
      'This is the review of Module 5. It uses only lessons 5.1–5.5: present perfect, past simple, <i>ever / never, been / gone</i>, transport and technology.', [
    cloze('Grammar cloze', 'Complete with the present perfect or the past simple.', [
        '[Have] you ever [been] (be) to South America? I [went] (go) to Peru two years ago. I [have never tried] (never / try) anything like the food there! My sister is there right now — she\'s [gone] (been / gone) to Cusco for a week. We [have already planned] (already / plan) our next trip together.'], stage='Grammar'),
    circle('Circle the correct form', None, [
        'I {have seen|saw*} that film last week.', 'She {has been*|was} to Paris three times.', 'Have you ever {went|been*} to Japan?', 'We {moved*|have moved} here in 2020.', "I've {never eaten*|never ate} snails.", "He's {been|gone*} to the shop — he'll be back soon."]),
    match('Vocabulary: transport and tech', 'Draw a line from each word to its meaning.', [
        ('ferry', 'A boat for passengers and cars.'), ('charger', 'You use it to charge a battery.'), ('underground', 'City train below ground.'), ('plug in', 'Connect a device to a socket.'), ('coach', 'A long-distance bus.'), ('turn off', 'Stop a machine.')], stage='Vocabulary'),
    mcq('Mini-reading', 'Read the text. Circle A, B or C.', [
        ("Was this the writer's first trip alone?", ['Yes', 'No', "Doesn't say"], 0), ('Does the writer still talk to the friends from Ireland?', ['Yes', 'No', "Doesn't say"], 0), ('Where did the writer stay?', ['In a hotel', 'With a host family', 'In a hostel'], 1)], cols=1, stage='Reading and writing',
        pre=reading("I've been to many countries, but I'll never forget my first trip alone. Two years ago, I flew to Ireland and stayed with a host family. I was nervous at first, but I've made friends there I still talk to today.", head='A memorable trip')),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('I have been to Rome in 2019.', 'I went to Rome in 2019.'), ('Did you ever try sushi?', 'Have you ever tried sushi?'), ('I go to work with the bus.', 'I go to work by bus.'), ('Close the light.', 'Turn off the light.'),
        ('She has went to Peru.', 'She has been / gone to Peru.'), ('I have lived here since three years.', 'I have lived here for three years.')]),
    order('Order the words', None, [
        ('ever / Have / been / you / abroad / ?', 'Have you ever been abroad?'), ('never / I / have / there / been', 'I have never been there.'), ('last / went / I / year / there', 'I went there last year.'),
        ('She / gone / has / home', 'She has gone home.'), ('plug / Please / your / in / charger', 'Please plug in your charger.')]),
    write('A memorable experience', 'Write 4 sentences about a memorable experience. Use the present perfect and the past simple.', 5,
          "I've never forgotten my first concert. I went with my best friend when I was 16, and we've been going together every year since then. It was an amazing night. I've never felt so happy.", 8),
], cando=['I can use present perfect and past simple.', 'I can use transport and technology vocabulary.', 'I can write about experiences.'])
