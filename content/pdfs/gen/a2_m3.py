import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../../scripts'))
from ws import *

I = "The exercises get harder step by step. Do them <strong>without</strong> looking at the lesson, then check the answer key and write your score in each box."
MOD = ('A2', 3, 'Plans &amp; Futures')
P = 'a2/m3/'
TRAPS = '<strong>Watch out!</strong> '

# ------------------------------------------------------------------ 3.1
sheet(P + '01-grammar-going-to', *MOD, 'Grammar', 'be going to &amp; Present Continuous for Future Plans', 1, I, [
    fill('be going to', 'Complete with <i>be going to</i> and the verb in brackets (positive, negative or question).', [
        'I [am going to study] (study) medicine next year.', 'They [aren\'t going to travel] (not / travel) this summer.', '[Is] she [going to visit] (visit) her family soon?',
        'We [are going to buy] (buy) a new car.', 'What [are] you [going to do] (do) tonight?', 'He [isn\'t going to come] (not / come) to the party.'], long=True, stage='Warm-up',
         tip='<strong>be going to + verb</strong> = plans and intentions: <i>I\'m going to learn Italian.</i> Also predictions with evidence: <i>Look at those clouds! It\'s going to rain.</i>'),
    cloze('Diary', 'Complete the diary with the <strong>present continuous</strong> for fixed arrangements.', [
        'Monday: I [am having] (have) dinner with Sam at 8 pm. Wednesday: We [are meeting] (meet) the dentist at 10 am. Saturday: My sister [is arriving] (arrive) from London in the morning. Sunday: My parents [are coming] (come) for lunch.'],
          tip='<strong>Present continuous for the future</strong> = fixed arrangements (a time, a place, other people, often tickets or bookings).'),
    circle('Plan or arrangement?', 'Circle the best option: <i>be going to</i> (general plan) or the <i>present continuous</i> (fixed arrangement).', [
        "I {am going to travel|am travelling*} to Peru next month — I've already bought the tickets.", "She {is going to study*|is studying} abroad one day, but she hasn't decided where yet.",
        'We {are going to meet|are meeting*} at the station at 6 pm on Friday.', 'One day I {am going to write*|am writing} a book.', 'I {am going to see|am seeing*} the dentist at 4 pm tomorrow.',
        'What {are you going to do*|are you doing} with your life?', 'They {are going to get married*|are getting married} — but they haven\'t chosen a date.', 'Look at that boy! He {is going to fall*|is falling} off his bike!'], stage='Practice'),
    match('Plans and reasons', 'Draw a line from each beginning to the best ending.', [
        ('Look at those clouds!', "It's going to rain."), ("I've decided:", "I'm going to learn Italian."), ("She's studying very hard,", "so she's going to pass the exam."),
        ("We've got the tickets:", "we're flying to Rome on Friday."), ('Careful with that glass!', "It's going to fall."), ("I'm tired,", "so I'm going to bed early.")]),
    order('Order the words', None, [
        ('going / What / are / to / you / do / ?', 'What are you going to do?'), ('are / We / meeting / at / six / Friday / on', 'We are meeting at six on Friday.'), ("isn't / going / to / She / come", "She isn't going to come."),
        ('this / Are / doing / you / weekend / anything / ?', 'Are you doing anything this weekend?'), ('to / going / be / It\'s / a / great / day', "It's going to be a great day.")]),
    rewrite('Make questions', 'Write a question for each prompt. Use <i>be going to</i> or the present continuous.', [
        ('(what / you / do / this weekend)', 'What are you going to do this weekend?'), ('(you / meet / your friends / tonight)', 'Are you meeting your friends tonight?'), ('(where / she / go / on holiday)', 'Where is she going on holiday?'),
        ('(they / buy / a house)', 'Are they going to buy a house?'), ('(when / you / see / the doctor)', 'When are you seeing the doctor?')], arrow=' → ', stage='Challenge'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('I go to travel to Peru.', 'I am going to travel to Peru.'), ("I'm going to travelling next year.", "I'm going to travel next year."), ('Tomorrow I go to the cinema with Ana.', "Tomorrow I'm going to the cinema with Ana."),
        ('Are you going to went to the party?', 'Are you going to go to the party?'), ('She is going study medicine.', 'She is going to study medicine.'), ('We are go to buy a car.', 'We are going to buy a car.')],
            tip=TRAPS + 'Spanish uses the present for future (<i>mañana voy al cine</i>); English needs <i>be going to</i> or the present continuous. After <i>to</i> always use the base verb.'),
    write('Your plans', 'Write 5 sentences about your future plans: two with <i>be going to</i>, two fixed arrangements (present continuous) and one prediction.', 5,
          "This summer I'm going to travel around Italy. In the future I'm going to learn to drive. On Friday I'm having dinner with my cousins. Next Saturday I'm seeing the dentist. Look at the sky: it's going to rain!", 8),
], cando=['I can talk about plans with <i>be going to</i>.', 'I can talk about fixed arrangements with the present continuous.', 'I can choose the right future form.'])

# ------------------------------------------------------------------ 3.2
sheet(P + '02-grammar-will-wont', *MOD, 'Grammar', 'will / won\'t — Predictions, Decisions &amp; Offers', 2, I, [
    fill('Predictions', 'Complete with <i>will</i> or <i>won\'t</i>.', [
        'In 50 years, robots [will] do most of the housework.', "I don't think people [will] use paper money anymore.", 'Life [will] probably be very different.', 'Some jobs [will] disappear completely.',
        'I think the exam [won\'t] be difficult.', 'Cars [won\'t] need drivers in the future.'], stage='Warm-up', cols=1,
         tip='<strong>will + base verb</strong> for predictions (<i>I think… / probably</i>), spontaneous decisions (<i>I\'ll have the pasta</i>), offers and promises (<i>I\'ll help you</i>).'),
    fill('Decisions and offers', 'Complete the mini-dialogues with <i>will</i> (or <i>\'ll</i>) and the verb in brackets.', [
        'A: It\'s really heavy! B: Don\'t worry, I [will help|\'ll help] (help) you.', 'A: I can\'t decide what to eat. B: OK, I [will have|\'ll have] (have) the pasta.', 'A: The phone is ringing! B: I [will answer|\'ll answer] (answer) it!',
        'A: I haven\'t got any money. B: Don\'t worry, I [will lend|\'ll lend] (lend) you some.', 'A: It\'s cold in here. B: I [will close|\'ll close] (close) the window.', 'A: Can you call me later? B: Of course, I [will call|\'ll call] (call) you at six.'], long=True),
    circle('will or going to?', 'Choose the correct form.', [
        'Look at those clouds! It {will rain|is going to rain*}.', 'I think I {will study*|am going to study} abroad one day — it\'s just an idea.', "I've decided — I {will book|am going to book*} the flights right now.",
        'A: I\'m cold. B: I {will close*|am going to close} the window.', 'Careful! You {will fall|are going to fall*}!', 'I think people {will live*|are going to live} longer in the future.',
        'We\'ve bought the tickets. We {will go|are going to go*} to Rome.', 'I\'m thirsty. I {will have*|am going to have} some water.'], stage='Practice'),
    match('What is it?', 'Draw a line from each sentence to its function.', [
        ("I'll carry your bag.", 'an offer'), ("I'll call you tonight, I promise.", 'a promise'), ('I think it will rain tomorrow.', 'a prediction'), ("I'll have the soup, please.", 'a spontaneous decision'),
        ("I won't tell anyone.", 'a promise'), ('Robots will do the housework.', 'a prediction')]),
    rewrite('Change the sentence', 'Rewrite each sentence as indicated.', [
        ('People will live on Mars. (negative)', "People won't live on Mars."), ('She will pass the exam. (question)', 'Will she pass the exam?'), ("It will be sunny tomorrow. (I don't think…)", "I don't think it will be sunny tomorrow."),
        ('They will arrive late. (negative)', "They won't arrive late."), ('You will help me. (question)', 'Will you help me?')], arrow=' →<br>'),
    order('Order the words', None, [
        ('think / I / will / win / team / our', 'I think our team will win.'), ("won't / I / anyone / tell", "I won't tell anyone."), ('will / What / in / happen / future / the / ?', 'What will happen in the future?'),
        ('open / I / the / will / door', 'I will open the door.'), ('probably / will / It / tomorrow / rain', 'It will probably rain tomorrow.')], stage='Challenge'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('I will to help you.', 'I will help you.'), ("I think it doesn't will rain.", "I don't think it will rain."), ('Will you to come with us?', 'Will you come with us?'), ('She will arrives soon.', 'She will arrive soon.'),
        ('I no will tell anyone.', "I won't tell anyone."), ('Maybe it will rains.', 'Maybe it will rain.')], tip=TRAPS + '<i>will</i> is a modal: no <i>to</i> after it, no <i>-s</i>, and the negative is <i>won\'t</i> (not <i>don\'t will</i>). In English we say <i>I don\'t think it will…</i>'),
    write('In ten years', 'Write 5 predictions about your life in 10 years. Use <i>will</i> and <i>won\'t</i> and words like <i>probably, I think, maybe</i>.', 5,
          "In ten years I'll probably live in another country. I think I'll have a job in a hospital. I won't live in a big city because I like quiet places. Maybe I'll have a family. I hope I'll be happy.", 8),
], cando=['I can make predictions with <i>will / won\'t</i>.', 'I can make spontaneous decisions, offers and promises.', 'I can choose between <i>will</i> and <i>be going to</i>.'])

# ------------------------------------------------------------------ 3.3
sheet(P + '03-vocabulary-travel', *MOD, 'Vocabulary', 'Travel, Luggage &amp; Accommodation', 3, I, [
    match('Word and definition', 'Draw a line from each word to its definition.', [
        ('suitcase', 'A bag for your clothes when travelling.'), ('boarding pass', 'The ticket you show to get on a plane.'), ('hostel', 'Cheap accommodation, often shared with other travellers.'),
        ('passport', 'The document you need to enter another country.'), ('luggage', 'All the bags you take on a trip.'), ('gate', 'The place at the airport where you get on the plane.')], stage='Warm-up'),
    sort('Accommodation', 'Write each word in the correct column.', None, {'Cheaper options': ['hostel', 'campsite', 'tent'], 'More comfortable options': ['hotel', 'apartment', 'guesthouse']}),
    wordsearch('Travel word search', 'Find the travel words in the grid.', ['passport', 'suitcase', 'hostel', 'ticket', 'luggage', 'gate', 'flight', 'hotel'], size=12, stage='Practice'),
    cross('Travel crossword', 'Complete the crossword.', [('PASSPORT', 3, 0, 'A'), ('HOSTEL', 1, 2, 'D'), ('GATE', 1, 7, 'D'), ('PLANE', 3, 0, 'D')],
          {'PASSPORT': 'You show it at the border to enter a country.', 'HOSTEL': 'Cheap accommodation where you share a room.', 'GATE': 'Where you wait before getting on the plane.', 'PLANE': 'A vehicle that flies.'}),
    dialog('At the airport', 'Complete the dialogue. Use: <i>passport, boarding pass, suitcase, gate, luggage, check in</i>.', [
        ('Staff', 'Good morning! Can I see your [passport] and your ticket, please?'), ('Passenger', 'Yes, here they are. Do I need to check in my [suitcase]?'),
        ('Staff', 'Yes, please put it on the scale. Here is your [boarding pass]. Your [gate] is 22, and it closes at 9:15.'), ('Passenger', 'Thank you. Is there a restaurant near the gate?'),
        ('Staff', 'Yes, past security. Have a nice flight!')], stage='Challenge'),
    circle('Odd one out', 'Circle the word that doesn\'t belong.', [
        '{passport|ticket|boarding pass|suitcase*}', '{hotel|hostel|campsite|airport*}', '{flight|gate|runway|tent*}', '{luggage|suitcase|backpack|passenger*}', '{book|reserve|cancel|landing*}', '{check in|take off|land|reservation*}'], sep=' — '),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('I travel in plane.', 'I travel by plane.'), ('I have two luggages.', 'I have two bags. / I have some luggage.'), ('I did a reservation.', 'I made a reservation.'), ('We stayed in a hotel of four stars.', 'We stayed in a four-star hotel.'),
        ('I lost my flight.', 'I missed my flight.'), ('The flight has retard.', 'The flight is delayed.')], tip=TRAPS + '<i>luggage</i> is uncountable (no plural, no <i>a</i>). <i>by</i> + transport (<i>by plane</i>); <i>make</i> a reservation; <i>miss</i> a flight (<i>lose</i> = no longer have).'),
    write('Your dream trip', 'Write 5 sentences about your dream trip: where you would like to go, how you would travel and what accommodation you prefer.', 5,
          "I'd like to travel to Japan. I'm going to go by plane and I'll stay in a small hotel in Tokyo. I prefer hostels because they're cheaper and you meet other travellers. I'll take a big suitcase and my passport. It will be the trip of my life!", 8),
], cando=['I can name travel documents, luggage and types of accommodation.', 'I can follow and complete an airport dialogue.', 'I can describe a trip I want to take.'])

# ------------------------------------------------------------------ 3.4
RT = reading("Are you free next weekend? Escape the city with our 2-night package! Includes: a room at the Lakeview Hostel, a boat trip on Saturday morning, and a guided walk on Sunday. Bring comfortable shoes and a rain jacket — the weather here changes fast! Price: $120 per person. Book before Friday to get a free breakfast.", head='Weekend Break: Lake Village') + reading(
    "<strong>From:</strong> Jamie &nbsp;&nbsp; <strong>To:</strong> Priya", "Hi Priya! I'm going to book the Lake Village weekend — are you coming? We're meeting at the station at 8 am on Saturday. I'm bringing my rain jacket because the website says the weather changes fast there. Let me know if you're going to join us before Friday, because we need to book before then for the free breakfast!", "Jamie", head='Email')
sheet(P + '04-reading-travel-website', *MOD, 'Reading', 'Travel Website &amp; Planning Emails', 4,
      'Two texts: a website advert and an email that <strong>quotes</strong> it. Find the same facts in both texts. Then do the exercises.', [
    mcq('Choose the correct answer', 'Circle A, B or C.', [
        ('How many nights does the package include?', ['One', 'Two', 'Three'], 1), ('What should visitors bring?', ['A boat', 'Comfortable shoes and a rain jacket', 'A tent'], 1),
        ('What do you get if you book before Friday?', ['A free boat trip', 'A discount', 'A free breakfast'], 2), ('What time are Jamie and Priya meeting?', ['8 am', 'Friday', 'Saturday night'], 0),
        ('Where are they going to stay?', ['At a hotel', 'At the Lakeview Hostel', 'In a tent'], 1)], cols=1, stage='Understanding'),
    tf('True or False?', None, [
        ('The guided walk is on Saturday.', False, 'on Sunday'), ('Jamie is bringing a rain jacket.', True, None), ('Priya must reply before Friday.', True, None), ('The package costs $120 per person.', True, None),
        ('The boat trip is on Sunday morning.', False, 'Saturday morning'), ('Jamie has already booked the trip.', False, "he's going to book")]),
    grid('The weekend plan', 'Complete the information about the weekend.', ['Detail', 'Information'], [
        ['Place', ''], ['Length', ''], ['Saturday', ''], ['Sunday', ''], ['Price', ''], ['Meeting time and place', '']],
         ['Place: Lake Village', 'Length: 2 nights', 'Saturday: boat trip in the morning', 'Sunday: guided walk', 'Price: $120 per person', 'Meeting: 8 am at the station on Saturday'], 6),
    rewrite('Answer the questions', 'Write full sentences.', [
        ('Why is Jamie bringing a rain jacket?', 'Because the website says the weather changes fast.'), ('When do they need to book?', 'Before Friday.'), ('What is included in the package?', 'A room at the hostel, a boat trip and a guided walk.'),
        ('Where are they meeting?', 'At the station.'), ('Who is Jamie writing to?', 'He is writing to Priya.')], stage='Using the language'),
    rewrite('Find the word', 'Find a word or phrase <em>in the texts</em> with the same meaning.', [
        ('Leave a place to relax →', 'escape'), ('Reserve a trip or room →', 'book'), ('Cost for each person →', 'price per person'), ('Not expensive: a ___ breakfast = costs nothing →', 'free'), ('Go with us →', 'join us')], arrow=' '),
    mcq('What does the sentence do?', 'Circle A, B or C.', [
        ('"Are you free next weekend?"', ['It makes an offer', 'It asks a question to attract people', 'It gives a prediction'], 1), ('"Let me know if you\'re going to join us."', ['It asks for an answer', 'It makes a promise', 'It gives an order'], 0),
        ('"I\'m going to book the weekend."', ['A fixed arrangement', 'A plan / intention', 'A prediction'], 1), ('"We\'re meeting at the station at 8 am."', ['A fixed arrangement', 'An offer', 'A promise'], 0)], cols=1),
    cloze('Summary', 'Complete the summary with words from the box.', [
        'The Lake Village package lasts [two] nights. It includes a room at the [hostel], a boat trip and a [guided] walk. Jamie is going to [book] it, and he is [meeting] Priya at the station at [8 am]. If they book before Friday, they get a free [breakfast].'],
          bank='two · hostel · guided · book · meeting · 8 am · breakfast'),
    write('Reply to Jamie', 'Write a reply from Priya (4–5 sentences). Say if you are coming, ask one question and say what you will bring.', 5,
          "Hi Jamie, Thanks for your email! Yes, I'm coming. I'll bring my rain jacket and comfortable shoes too. What time does the boat trip start on Saturday? See you at the station at 8 am. Priya", 8),
], cando=['I can find information in a website advert and an email.', 'I can understand the purpose of what people write.', 'I can write a short reply to an email about plans.'], pre=RT)

# ------------------------------------------------------------------ 3.5
TASK = '<div class="reading-text"><p><strong>Task.</strong> You want to go to a concert with a friend next month. Write an email to your friend. In your email, you should:</p><p>• say which concert you want to go to<br>• suggest a day and time to meet<br>• ask if your friend wants to have dinner before the concert</p><p>Write your email in 25 words or more.</p></div>'
sheet(P + '05-writing-planning-email', *MOD, 'Writing', 'An Email Making Plans', 5,
      'Today you write an email to make plans. <strong>Read the task first</strong>: the three points are compulsory. Practise the phrases, plan and write.', [
    match('Useful phrases', 'Match each function with a phrase.', [
        ('Suggesting', "Why don't we go to the cinema?"), ('Asking a question', 'Would you like to come?'), ('Making an offer', 'Shall I book the tickets?'), ('Accepting', "Great idea! I'd love to."),
        ('Declining politely', "I'm sorry, I can't. I'm busy that day.")], stage='Warm-up'),
    fill('Complete the phrases', 'Complete each phrase with one word.', [
        'Why [don\'t] we meet at six?', 'Would you like [to] have dinner before the concert?', 'Shall I [book] the tickets?', 'What [about] Saturday at eight?', 'Let me [know] what you think.', 'I\'m [looking] forward to it!'], cols=1),
    order('Order the words', None, [
        ('we / go / Why / don\'t / together / ?', "Why don't we go together?"), ('Saturday / about / What / evening / ?', 'What about Saturday evening?'), ('to / forward / seeing / I\'m / looking / you', "I'm looking forward to seeing you."),
        ('Shall / the / I / tickets / book / ?', 'Shall I book the tickets?'), ('you / like / to / dinner / have / Would / with / me / ?', 'Would you like to have dinner with me?')], stage='Practice'),
    circle('Choose the best phrase', None, [
        '{Why don\'t we*|Why we don\'t} meet at 7?', 'Would you like {to go*|going} to the concert?', '{Shall we*|Shall we to} meet outside?', 'I\'m {looking forward to*|looking forward} seeing you.',
        'Let me know {if you can*|that you can} come.', '{Dear Ana,*|Querida Ana,}'], cols=2),
    cloze('Model email', 'Complete the model email with words from the box.', [
        'Hi Sam, [Do] you want to come to a concert next month? Coldplay [are] playing at the Arena on 15 June. [Why] don\'t we meet at 7 pm outside the station? [Would] you like to have dinner before the concert? [Let] me know! [See] you soon, Alex'],
          bank='Do · are · Why · Would · Let · See'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ("Why we don't go to the cinema?", "Why don't we go to the cinema?"), ('Do you want that we meet at 7?', 'Do you want to meet at 7?'), ('Would you like going to the concert?', 'Would you like to go to the concert?'),
        ('Shall we to meet at six?', 'Shall we meet at six?'), ("I'm agree with the plan.", 'I agree with the plan.'), ('Waiting your answer. Kisses.', 'Let me know what you think. Love, …')], stage='Challenge'),
    grid('Plan your email', 'Complete the plan for the task. Write your ideas (words, not sentences).', ['Point', 'Your ideas'], [
        ['Which concert?', ''], ['Day and time to meet', ''], ['Dinner before the concert?', ''], ['Greeting and ending', ''], ['One extra detail (place, price…)', ''], ['A closing phrase', '']], 'Personal answers.', 6),
    write('Write your email', 'Write your email for the task above. Cover all three points. Write 35–45 words.', 7,
          "Hi Sam, Do you want to come to a concert next month? Coldplay are playing at the Arena on 15 June. Why don't we meet at 7 pm outside the station? Would you like to have dinner before the concert? There's a nice Italian restaurant near there. Let me know! See you soon, Alex", 10),
], cando=['I can read a task and cover every point.', 'I can suggest, ask, offer and answer in an email.', 'I can write a short email to make plans.'],
      checklist=['I covered the three points of the task.', 'I used a greeting and a closing (<i>Hi …, / See you soon,</i>).', 'I used a suggestion (<i>Why don\'t we…?</i>) and a question (<i>Would you like to…?</i>).', 'I used future forms correctly (<i>going to / present continuous</i>).', 'I wrote at least 25 words and checked spelling.'], pre=TASK)

# ------------------------------------------------------------------ 3.6
sheet(P + '06-review-module-3', *MOD, 'General Review', 'Module 3 Review — Plans &amp; Futures', 6,
      'This is the review of Module 3. It uses only lessons 3.1–3.5: <i>be going to</i>, present continuous for the future, <i>will / won\'t</i>, travel vocabulary and plans.', [
    cloze('Grammar cloze', 'Complete with <i>be going to</i>, the present continuous or <i>will / won\'t</i>.', [
        'Next year, I [am going] (go) to Japan — I\'ve already booked the flights! I [am meeting] (meet) my cousin there on the 3rd of May, it\'s all arranged. I think the trip [will be] (be) amazing. Look at those clouds — it [is going to rain] (rain) soon. Don\'t worry, I [will help] (help) you with your bags!'], stage='Grammar'),
    circle('Circle the correct form', None, [
        'We {are meeting*|will meet} at the station at six (arranged).', 'Look out! The glass {will fall|is going to fall*}!', 'A: I\'m thirsty. B: I {will get*|am going to get} you a drink.', 'I think people {will live*|are going to live} on Mars one day.',
        'I {won\'t*|don\'t will} tell anyone, I promise.', 'She {is going to study*|studies} medicine next year (her plan).']),
    match('Vocabulary: travel', 'Draw a line from each word to its meaning.', [
        ('passport', 'You need it to enter a country.'), ('hostel', 'Cheap, shared accommodation.'), ('boarding pass', 'You show it to get on the plane.'), ('suitcase', 'A bag for your clothes.'),
        ('gate', 'Where you wait to get on the plane.'), ('luggage', 'All your bags on a trip.')], stage='Vocabulary'),
    fill('Collocations', 'Complete with <i>by, in, at, on</i> or <i>for</i>.', [
        'We travel [by] train.', 'I\'m going to stay [at] a hostel.', 'The flight leaves [at] 6 am.', 'We are meeting [at] the airport [on] Saturday.', 'The tickets are [for] Friday.', 'I arrived [in] London yesterday.'], cols=1),
    mcq('Mini-reading', 'Read the text. Circle A, B or C.', [
        ('What time are they meeting?', ['6 am', '6 pm', 'Saturday night'], 0), ("What's the weather going to be like?", ['Rainy', 'Sunny', 'Cold'], 1), ('What is the writer going to bring?', ['A first-aid kit', 'Light clothes', 'A rain jacket'], 0)], cols=1, stage='Reading and writing',
        pre=reading("We're meeting at the airport at 6 am on Saturday — please don't be late! I've checked the weather and it's going to be sunny all week, so bring light clothes. I'll bring a first-aid kit, just in case.", head='Trip update')),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('I go to travel to Peru.', 'I am going to travel to Peru.'), ('I will to help you.', 'I will help you.'), ('Tomorrow I go to the cinema with Ana.', "Tomorrow I'm going to the cinema with Ana."),
        ('I have two luggages.', 'I have two bags / some luggage.'), ('I did a reservation.', 'I made a reservation.'), ('Why we don\'t go together?', "Why don't we go together?")]),
    order('Order the words', None, [
        ('going / are / to / What / do / you / ?', 'What are you going to do?'), ("won't / It / rain / tomorrow", "It won't rain tomorrow."), ('meeting / at / We / are / airport / the', 'We are meeting at the airport.'),
        ('book / I / the / will / tickets', 'I will book the tickets.'), ('Shall / do / I / it / ?', 'Shall I do it?')]),
    write('A weekend trip', 'Write a short email (35–45 words) to a friend suggesting a weekend trip. Include a suggested day and one activity.', 7,
          "Hi Laura, Why don't we go to the coast next weekend? We can leave on Saturday morning and come back on Sunday. We're going to swim, and I'll bring the food. Would you like to come? Let me know! Love, Ana", 10),
], cando=['I can use <i>be going to</i>, the present continuous and <i>will</i> for the future.', 'I can use travel vocabulary.', 'I can read and write short emails about plans.'])
