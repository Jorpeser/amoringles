import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../../scripts'))
from ws import *

I = "The exercises get harder step by step. Do them <strong>without</strong> looking at the lesson, then check the answer key and write your score in each box."
MOD = ('A1', 3, 'My World')
P = 'a1/m3/'

# ------------------------------------------------------------------ 3.1
sheet(P + '01-grammar-there-is-are', *MOD, 'Grammar', 'There is/are, some/any &amp; Prepositions of Place', 1, I, [
    fill('There is or there are?', 'Complete each sentence.', [
        '[There is|There\'s] a lamp on the desk.', '[There are] two windows in this room.', '[There is|There\'s] some milk in the fridge.',
        '[There are] a lot of books on the shelf.', '[There are] no chairs in the kitchen.', '[There is|There\'s] a park near my house.'], stage='Warm-up'),
    circle('some or any?', 'Circle the correct word.', [
        'There are {some*|any} apples in the bowl.', 'Is there {some|any*} coffee left?', "We haven't got {some|any*} bread.", "There's {some*|any} cheese in the fridge.",
        'Have you got {some|any*} questions?', "There aren't {some|any*} cars in the street.", 'I\'d like {some*|any} water, please.', 'Are there {some|any*} shops here?'],
           tip='<strong>some</strong> → positive sentences. <strong>any</strong> → negatives and questions.'),
    cloze('Where is it?', 'Complete the description with <i>in, on, under, next to</i> or <i>between</i>.', [
        'The cat is [under] the sofa. The lamp is [on] the small table. There\'s a box [under] the bed. The mirror is [between] the wardrobe and the window. The keys are [in] my bag. The bed is [next to] the window.'],
          bank='in · on · under · next to · between'),
    grid('There is / There are', 'Complete the table.', ['Positive (+)', 'Negative (−)', 'Question (?)'], [
        ['There is a bank here.', '', ''], ['', "There aren't any chairs.", ''], ['', '', 'Is there a shop near here?'],
        ['There are some books.', '', ''], ['', "There isn't any milk.", ''], ['', '', 'Are there any students?']],
         ["Row 1: There isn't a bank here. / Is there a bank here?", "Row 2: There are some chairs. / Are there any chairs?", "Row 3: There is a shop near here. / There isn't a shop near here.",
          "Row 4: There aren't any books. / Are there any books?", "Row 5: There is some milk. / Is there any milk?", "Row 6: There are some students. / There aren't any students."], 12, stage='Practice'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('Have a lamp on the desk.', 'There is a lamp on the desk.'), ('There is two windows.', 'There are two windows.'), ('Is there any apples?', 'Are there any apples?'),
        ("There aren't some chairs.", "There aren't any chairs."), ('The book is in the table.', 'The book is on the table.'), ('I live in the second floor.', 'I live on the second floor.'),
        ('In my room is a big bed.', 'In my room there is a big bed.')], stage='Challenge',
            tip='<strong>Watch out!</strong> Spanish says "hay" without a subject; English always needs <i>there</i>. And <i>on</i> (not <i>in</i>) for surfaces and floors.'),
    tf("Ben's bedroom", None, [
        ('The bed is next to the window.', True, None), ('The desk is between the bed and the wardrobe.', True, None), ('There are three posters on the wall.', False, 'two'),
        ('The lamp is on the desk.', True, None), ('There are some books on the desk.', False, 'under the bed'), ('There are clothes on the floor.', False, "there aren't any")],
       pre=reading("This is Ben's bedroom. There's a bed next to the window and there's a desk between the bed and the wardrobe. There are two posters on the wall and a lamp on the desk. There are some books under the bed, but there aren't any clothes on the floor!")),
    order('Order the words', None, [
        ('there / any / is / milk / ?', 'Is there any milk?'), ('are / some / There / chairs / in / room / the', 'There are some chairs in the room.'),
        ("isn't / a / garage / There", "There isn't a garage."), ('between / the / is / lamp / The / and / bed / sofa', 'The lamp is between the bed and the sofa.'),
        ('any / aren\'t / There / pictures', "There aren't any pictures.")]),
    write('Your bedroom', 'Write 4–5 sentences describing your bedroom. Use <i>there is / there are</i>, <i>some / any</i> and a preposition of place.', 5,
          "There's a small bed next to the window. There's a desk between the bed and the wardrobe. There are some books on the desk and a lamp. There aren't any posters on the wall. My shoes are under the bed.", 8),
], cando=['I can say what there is in a place with <i>there is / there are</i>.', 'I can use <i>some</i> and <i>any</i> correctly.', 'I can say where things are: <i>in, on, under, next to, between</i>.'])

# ------------------------------------------------------------------ 3.2
sheet(P + '02-grammar-can-imperatives', *MOD, 'Grammar', 'Can / Can\'t &amp; Imperatives', 2, I, [
    fill('Can or can\'t?', 'Complete with <i>can</i> or <i>can\'t</i>.', [
        'Birds [can] fly.', 'A cat [can\'t] drive a car.', 'Fish [can] swim.', 'A baby [can\'t] read a book.', 'Penguins [can\'t] fly, but they [can] swim.', 'I [can] speak Spanish.',
        'We [can\'t] see the sun at night.', 'Cars [can] go very fast.'], cols=2, stage='Warm-up'),
    match('Sign and instruction', 'Draw a line from each sign to the instruction.', [
        ('A cigarette with a red line', "Don't smoke."), ('A dog with a red line', "Don't bring dogs here."), ('A mobile phone with a line', 'Turn off your phone.'),
        ('A warning triangle', 'Be careful!'), ('A running person with a red line', "Don't run."), ('A finger on lips', 'Be quiet, please.')]),
    rewrite('Make it an order', 'Rewrite each sentence as an imperative (an order).', [
        ('You should open the window.', 'Open the window.'), ("You shouldn't run in the corridor.", "Don't run in the corridor."),
        ('You should be quiet in the library.', 'Be quiet in the library.'), ("You shouldn't touch that.", "Don't touch that."),
        ('You should listen to the teacher.', 'Listen to the teacher.'), ("You shouldn't be late.", "Don't be late.")], stage='Practice'),
    dialog('Asking for permission', 'Complete the mini-dialogues with <i>can</i> or <i>can\'t</i> (or <i>Can</i> at the start of a question).', [
        ('A', '[Can] I open the window, please?'), ('B', 'Yes, of course you [can].'), ('A', '[Can] we use the computers in the library?'),
        ('B', 'No, sorry, you [can\'t] — they\'re for staff only.'), ('A', '[Can] you help me with this exercise?'), ('B', 'Sure, I [can].')]),
    grid('Skills survey', 'Answer for you: <i>Yes, I can.</i> or <i>No, I can\'t.</i>', ['Can you…?', 'Your answer'], [
        ['…swim?', ''], ['…play the guitar?', ''], ['…speak French?', ''], ['…ride a bike?', ''], ['…cook pasta?', ''], ['…drive a car?', '']],
         'Personal answers: Yes, I can. / No, I can\'t. (Short answers use <i>can</i>, never <i>I can swim</i> as the answer.)', 6),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('I can to swim.', 'I can swim.'), ('She cans play the guitar.', 'She can play the guitar.'), ('Do you can cook?', 'Can you cook?'), ("Don't to run!", "Don't run!"),
        ("He can't to speak French.", "He can't speak French."), ('Not smoke here.', "Don't smoke here."), ('Can you speaking English?', 'Can you speak English?')],
            stage='Challenge', tip='<strong>Watch out!</strong> <i>can</i> never takes <i>-s</i> and never takes <i>to</i>: <i>She can swim</i>. Questions: <i>Can you…?</i> (no <i>do</i>).'),
    order('Polite requests', 'Put the words in order.', [
        ('you / open / can / the / window / please / ?', 'Can you open the window, please?'), ("can't / swim / I", "I can't swim."), ('here / Don\'t / phone / your / use', "Don't use your phone here."),
        ('I / can / sit / here / ?', 'Can I sit here?'), ('careful / Be / !', 'Be careful!')]),
    write('Rules and skills', 'Write 3 rules for a library or a classroom (use imperatives) and 2 sentences about what you can and can\'t do.', 5,
          "Be quiet. Don't use your phone. Turn off the computers at the end. I can swim and I can cook pasta, but I can't play the guitar.", 8),
], cando=['I can say what I can and can\'t do.', 'I can give orders and prohibitions: <i>Open…</i>, <i>Don\'t…</i>', 'I can ask for permission with <i>Can I…?</i>'])

# ------------------------------------------------------------------ 3.3
sheet(P + '03-vocabulary-house-city', *MOD, 'Vocabulary', 'House, Furniture &amp; City Places', 3, I, [
    sort('Which room?', 'Write each piece of furniture or object in the room where you usually find it.', None, {
        'Bedroom': ['bed', 'wardrobe'], 'Living room': ['sofa', 'armchair'], 'Kitchen': ['oven', 'fridge'], 'Bathroom': ['shower', 'bath']}, stage='Warm-up'),
    match('Places in town', 'Draw a line from each place to what you do there.', [
        ('post office', 'You buy stamps.'), ("chemist's", 'You buy medicine.'), ('bakery', 'You buy bread.'), ('library', 'You borrow books.'),
        ('supermarket', 'You do the shopping for food.'), ('bank', 'You keep your money.')]),
    circle('Where do you…?', 'Circle the correct place.', [
        'You sleep in the {bedroom*|kitchen}.', 'You take a shower in the {bathroom*|living room}.', 'You keep food cold in the {fridge*|oven}.',
        'You borrow books at the {library*|bakery}.', 'You buy stamps at the {post office*|bank}.', "You buy medicine at the {chemist's*|supermarket}.",
        'You relax on the {sofa*|bath} and watch TV.', 'You cook in the {kitchen*|bedroom}.'], stage='Practice'),
    cross('Places crossword', 'Complete the crossword.', [('BAKERY', 3, 0, 'A'), ('LIBRARY', 1, 0, 'D'), ('PARK', 1, 4, 'D'), ('BANK', 0, 2, 'D')],
          {'BAKERY': 'You buy bread here.', 'LIBRARY': 'You borrow books here.', 'PARK': 'A green place with trees and grass.', 'BANK': 'You keep your money here.'}),
    match('Classroom language', 'Draw a line from each expression to its use.', [
        ('Can you repeat that, please?', 'Asking someone to say it again.'), ('How do you spell it?', 'Asking for the letters of a word.'), ('What does "furniture" mean?', 'Asking for a definition.'),
        ("I don't understand.", "Saying you're confused."), ('How do you say "mesa" in English?', 'Asking for a translation.')]),
    circle('Odd one out', 'Circle the word that doesn\'t belong.', [
        '{bed|wardrobe|sofa*|pillow}', '{oven|fridge|cooker|armchair*}', '{bakery|bank|library|kitchen*}', '{shower|bath|toilet|desk*}', '{park|supermarket|shopping centre|bedroom*}', '{flat|house|building|library*}'], sep=' — '),
    cloze('Excuse me, where is…?', 'Complete the conversation with words from the box.', [
        '— Excuse me, is there a [bank] near here? — Yes, it\'s next to the [library]. — And where can I buy bread? — At the [bakery], it\'s opposite the [park]. — Thanks! — You\'re welcome. — Oh, and a [post office]? — Sorry, I [don\'t] know.'],
          bank='bank · library · bakery · park · post office · don\'t', stage='Challenge'),
    write('Your home and your city', 'Write 4–5 sentences: the rooms in your home and 2–3 places near it.', 5,
          "My flat has a kitchen, a living room, two bedrooms and a bathroom. There's a big sofa in the living room. Near my flat there's a bakery, a library and a park. The supermarket is next to the bank.", 8),
], cando=['I can name rooms and furniture.', 'I can name places in a town and say what I do there.', 'I can use classroom phrases to ask for help.'])

# ------------------------------------------------------------------ 3.4
RT = reading("The Round House is a very unusual home in the countryside. It hasn't got any corners — every room is round! On the ground floor, there's a big kitchen and a living room with a wood fire in the middle. There's also a small bathroom next to the kitchen.",
             "Upstairs, there are two bedrooms and another bathroom. From the bedroom windows, you can see the garden and a lake. There isn't a garage, but there's a bicycle shed next to the front door. The family who lives there says it's a bit strange at first, but now they love it — every room feels cosy and full of light.", head='An Unusual House')
sheet(P + '04-reading-unusual-house', *MOD, 'Reading', 'An Unusual House', 4,
      'Read the text <strong>once</strong> for the general idea. Then do the exercises, going back to the text to find each answer.', [
    mcq('Choose the correct answer', 'Circle A, B or C.', [
        ('Where is the Round House?', ['In the city', 'In the countryside', 'By the sea'], 1), ('What is special about the rooms?', ['They are round', 'They are very big', 'They have no windows'], 0),
        ('How many bedrooms are there?', ['One', 'Two', 'Three'], 1), ('Where is the small bathroom?', ['Next to the kitchen', 'Upstairs', 'Next to the front door'], 0),
        ('What can you see from the bedrooms?', ['The sea', 'A garden and a lake', 'A park'], 1)], cols=1, stage='Understanding'),
    mcq('True, False or Doesn\'t say?', 'Circle A, B or C.', [
        ('The house has got a garage.', ['True', 'False', "Doesn't say"], 1), ('You can see a lake from the bedroom.', ['True', 'False', "Doesn't say"], 0),
        ('The house is very expensive.', ['True', 'False', "Doesn't say"], 2), ('The family is happy living there now.', ['True', 'False', "Doesn't say"], 0),
        ('There is a wood fire in the living room.', ['True', 'False', "Doesn't say"], 0), ('The family has got three children.', ['True', 'False', "Doesn't say"], 2)], cols=1,
        tip='<strong>Doesn\'t say</strong> means the text gives no information about it. Don\'t guess from your own ideas!'),
    grid('Where is it?', 'Write <i>ground floor</i> or <i>upstairs</i>. Then write the room or place it is next to if the text says it.', ['Room / thing', 'Ground floor or upstairs?'], [
        ['Kitchen', ''], ['Living room', ''], ['Small bathroom', ''], ['Bedrooms', ''], ['Another bathroom', '']],
         ['Kitchen: ground floor', 'Living room: ground floor', 'Small bathroom: ground floor (next to the kitchen)', 'Bedrooms: upstairs (two)', 'Another bathroom: upstairs'], 5),
    rewrite('Find the word', 'Find a word <em>in the text</em> for each meaning.', [
        ('A building where you keep a car →', 'garage'), ('A large area of water with land around it →', 'lake'), ('Comfortable and warm →', 'cosy'),
        ('A small building where you keep bicycles →', 'bicycle shed'), ('The floor at street level →', 'ground floor')], arrow=' ', stage='Using the language'),
    rewrite('Answer the questions', 'Write full sentences.', [
        ('Is the house in the city?', "No, it isn't. It's in the countryside."), ('Has the house got any corners?', "No, it hasn't."), ('Where is the living room?', 'On the ground floor.'),
        ('Is there a garage?', "No, there isn't."), ('How does the family feel about the house now?', 'They love it.')]),
    cloze('Summary', 'Complete the summary with words from the box.', [
        'The Round House is in the [countryside]. All the rooms are [round]. Downstairs there is a big [kitchen] and a living room with a [fire]. [Upstairs] there are two bedrooms. There isn\'t a [garage], but there\'s a bicycle shed. The family love their [cosy] home.'],
          bank='countryside · round · kitchen · fire · upstairs · garage · cosy'),
    match('Match the beginnings and endings', None, [
        ('The Round House is', 'in the countryside.'), ('There are two bedrooms', 'upstairs.'), ('The living room has got', 'a wood fire.'), ('There is a bicycle shed', 'next to the front door.'),
        ('From the bedrooms you can see', 'the garden and a lake.')]),
    write('Your dream home', 'Would you like to live in the Round House? Write 4–5 sentences about your ideal home. Use <i>there is / there are</i>.', 5,
          "My ideal home is a big house near the sea. There are four bedrooms and two bathrooms. There's a large kitchen and a garden with some trees. There isn't a garage, but there's a small terrace.", 8),
], cando=['I can find specific information in a text about a house.', 'I can answer True / False / Doesn\'t say.', 'I can describe a home with <i>there is / there are</i>.'], pre=RT)

# ------------------------------------------------------------------ 3.5
sheet(P + '05-writing-describe-house', *MOD, 'Writing', 'Describe Your House or Neighbourhood', 5,
      'Today you write a paragraph about your home. First practise the vocabulary and the structures, then plan, then write.', [
    fill('Useful vocabulary', 'Complete each sentence with a word from the box.', [
        'My flat is on the third [floor].', 'The park is [next to] my house.', "I've got a nice [view] of the mountains.", 'My neighbourhood is very [quiet] at night.',
        'I live in a [flat], not in a house.', 'The school is two minutes [away].'], bank='floor · next to · quiet · view · flat · away', stage='Warm-up'),
    circle('in, on or at?', 'Circle the correct preposition.', [
        'My flat is {on*|in} the third floor.', 'I live {in*|on} a small town.', 'The cat is {under*|between} the table.', 'The park is {next to*|in} my house.',
        'My bedroom is {on|in*} the first floor of the house.', 'There is a supermarket {near*|between} here.']),
    match('Complete the sentence', 'Draw a line from each beginning to its ending.', [
        ('My flat is', 'on the third floor.'), ('There is a park', 'near my house.'), ('My neighbourhood is', 'very quiet.'), ('From my window', 'I can see the mountains.'),
        ('My bedroom is', 'small but cosy.'), ('The bus stop is', 'two minutes away.')], stage='Practice'),
    order('Order the words', None, [
        ('flat / is / My / on / floor / the / second', 'My flat is on the second floor.'), ('a / is / There / near / bakery / my / house', 'There is a bakery near my house.'),
        ('quiet / neighbourhood / very / is / My', 'My neighbourhood is very quiet.'), ('view / nice / I\'ve / a / got', "I've got a nice view."),
        ('next / is / park / The / to / school / the', 'The park is next to the school.')]),
    rewrite('Join the ideas', 'Join each pair of sentences with <i>and</i> or <i>but</i>.', [
        ('My flat is small. It is nice. (but)', 'My flat is small but nice.'), ('There is a park. There is a library. (and)', 'There is a park and a library.'),
        ('My street is quiet. It is very busy at weekends. (but)', 'My street is quiet but it is very busy at weekends.'), ('I have a balcony. I have a view of the sea. (and)', 'I have a balcony and a view of the sea.'),
        ('The kitchen is small. It is clean. (but)', 'The kitchen is small but clean.')]),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('My flat is in the third floor.', 'My flat is on the third floor.'), ('In my room there are a big bed.', 'In my room there is a big bed.'),
        ('My neighbourhood is very quite.', 'My neighbourhood is very quiet.'), ('There is a park near of my house.', 'There is a park near my house.'),
        ('My flat has not a balcony.', "My flat hasn't got a balcony."), ('I live in house.', 'I live in a house.')],
            stage='Challenge', tip='<strong>Watch out!</strong> <i>quiet</i> (tranquilo) ≠ <i>quite</i> (bastante). Floors take <i>on</i>. After <i>near</i> there is no <i>of</i>.'),
    grid('Plan your paragraph', 'Write notes (words, not sentences).', ['Question', 'Your notes'], [
        ['House or flat?', ''], ['How many rooms?', ''], ['Favourite room and why?', ''], ["What's near your home?", ''], ['Is it quiet or noisy?', ''], ['Your view?', '']],
         'Personal answers.', 6),
    write('Write your paragraph', 'Write 40–50 words describing your home or neighbourhood. Use <i>there is / there are</i> and prepositions of place.', 6,
          "I live in a flat on the third floor. There are three rooms: a bedroom, a living room and a kitchen. My favourite room is the living room because there's a big window and a nice view of the park. My neighbourhood is quiet and there's a bakery next to my building.", 10),
], cando=['I can name the parts of a home and say where it is.', 'I can use <i>there is / there are</i> and prepositions in a paragraph.', 'I can plan, write and check a short text about my home.'],
      checklist=['I used <i>there is / there are</i> correctly.', 'I used at least two prepositions of place (<i>in, on, next to, near…</i>).', 'I wrote 40–50 words in complete sentences.', 'I used <i>on</i> for floors and <i>quiet</i> (not <i>quite</i>).', 'I checked spelling and capital letters.'])

# ------------------------------------------------------------------ 3.6
sheet(P + '06-review-module-3', *MOD, 'General Review', 'Module 3 Review — My World', 6,
      'This is the review of Module 3. It uses only lessons 3.1–3.5: <i>there is/are</i>, <i>some/any</i>, prepositions, <i>can/can\'t</i>, imperatives, house and city vocabulary.', [
    cloze('Grammar cloze', 'Complete with <i>there is/are</i>, <i>some/any</i>, <i>can/can\'t</i> or an imperative.', [
        '[There\'s|There is] a small garden behind my house. [There are] some trees, but [there aren\'t] any flowers yet — I want to plant some! I [can] swim in the pool next door, but I [can\'t] use it without asking first. [Ask] (ask) my neighbour before you go in.'], stage='Grammar'),
    circle('Circle the correct word', None, [
        'Is there {some|any*} milk?', 'There {is|are*} two bedrooms.', 'The lamp is {on*|in} the table.', '{Can*|Do} you swim?', "{Don't*|Not} run in the corridor!", 'She {cans|can*} play the piano.']),
    match('Vocabulary: house and city', 'Draw a line from each word to its use.', [
        ('wardrobe', 'You keep your clothes in it.'), ('bakery', 'You buy bread here.'), ('library', 'You borrow books here.'), ('fridge', 'You keep food cold in it.'),
        ('chemist\'s', 'You buy medicine here.'), ('post office', 'You buy stamps here.')], stage='Vocabulary'),
    cross('Review crossword', 'Complete the crossword.', [('KITCHEN', 3, 0, 'A'), ('FRIDGE', 1, 1, 'D'), ('HOUSE', 3, 4, 'D'), ('BANK', 1, 6, 'D')],
          {'KITCHEN': 'The room where you cook.', 'FRIDGE': 'You keep food cold in it.', 'HOUSE': 'A building where a family lives.', 'BANK': 'You keep your money here.'}),
    mcq('Mini-reading', 'Read the text. Circle A, B or C.', [
        ('How many rooms does the writer mention?', ['Two', 'Three', 'Four'], 2), ('Can the writer have a pet?', ['Yes', 'No', "Doesn't say"], 1),
        ('Where is the park?', ['Next to the building', 'Far from the flat', 'Behind the kitchen'], 0)], cols=1, stage='Reading and writing',
        pre=reading("My new flat is small but perfect for me. There's a bedroom, a kitchen and a tiny living room. I can't have pets here, but there's a lovely park just next to the building where I can watch other people's dogs!")),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('Have a big sofa in the living room.', 'There is a big sofa in the living room.'), ('I live in the third floor.', 'I live on the third floor.'),
        ('She cans swim very well.', 'She can swim very well.'), ('Is there any apples?', 'Are there any apples?'), ("Don't to touch that!", "Don't touch that!"), ('My street is very quite.', 'My street is very quiet.')]),
    order('Order the words', None, [
        ('chairs / aren\'t / There / any', "There aren't any chairs."), ('bank / is / the / next / library / to / The', 'The bank is next to the library.'), ('you / can / the / repeat / please / that / ?', 'Can you repeat that, please?'),
        ('some / There / in / are / fridge / the / eggs', 'There are some eggs in the fridge.'), ('quiet / Be / library / in / the', 'Be quiet in the library.')]),
    write('Your ideal home', 'Write 4–5 sentences about your ideal home. Use <i>there is/are</i>, a preposition of place and <i>can</i>.', 5,
          "My ideal home is a flat near the sea. There are two bedrooms and a big living room. There's a balcony next to the kitchen. I can see the beach from my window. There aren't any neighbours above me!", 10),
], cando=['I can describe where things are in a house.', 'I can use <i>can / can\'t</i> and imperatives for permission, orders and rules.', 'I can talk about places in a town.'])
