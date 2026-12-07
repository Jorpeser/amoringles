import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../../scripts'))
from ws import *

I = "The exercises get harder step by step. Do them <strong>without</strong> looking at the lesson, then check the answer key and write your score in each box."
MOD = ('A1', 5, 'Likes &amp; Food')
P = 'a1/m5/'
TRAPS = '<strong>Watch out!</strong> '
YN = ['True', 'False', "Doesn't say"]

# ------------------------------------------------------------------ 5.1
sheet(P + '01-grammar-likes-object-pronouns', *MOD, 'Grammar', 'like/love/hate + -ing &amp; Object Pronouns', 1, I, [
    fill('-ing spelling', 'Write the <i>-ing</i> form of each verb.', [
        'swim → [swimming]', 'dance → [dancing]', 'run → [running]', 'read → [reading]', 'write → [writing]', 'sit → [sitting]', 'cook → [cooking]', 'shop → [shopping]',
        'travel → [travelling|traveling]', 'play → [playing]'], cols=2, stage='Warm-up',
         tip='<strong>Spelling:</strong> verbs ending in <i>-e</i> lose it (<i>dance → dancing</i>); short verbs with one vowel + one consonant double it (<i>run → running</i>).'),
    match('Subject → object pronoun', 'Draw a line from each subject pronoun to its object pronoun.', [
        ('I', 'me'), ('you', 'you'), ('he', 'him'), ('she', 'her'), ('it', 'it'), ('we', 'us'), ('they', 'them')]),
    circle('Subject or object pronoun?', 'Circle the correct pronoun.', [
        'I like my sister. I like {she|her*} a lot.', 'Tom is my friend. {He*|Him} is very funny.', 'Look at {they|them*}! They are dancing.', 'My parents love {we|us*}.',
        'Can you help {I|me*}, please?', 'The dog is hungry. Give {it*|its} some food.', '{We*|Us} like pizza.', 'I don\'t know {he|him*}.'], stage='Practice'),
    fill('like, love or hate + -ing', 'Complete the sentences with the verb in brackets + <i>-ing</i>. Use the right form of <i>like / love / hate</i>.', [
        'I [love cooking] (love / cook) at the weekend.', 'My best friend [hates getting up] (hate / get up) early.', 'We [like watching] (like / watch) films together.',
        'My brother [loves playing] (love / play) video games.', 'They [hate waiting] (hate / wait) for the bus.', 'She [likes swimming] (like / swim) in the sea.'], long=True),
    rewrite('Use an object pronoun', 'Rewrite each sentence. Replace the words in bold with an object pronoun (<i>me, you, him, her, it, us, them</i>).', [
        ('I like <b>my sister</b> a lot.', 'I like her a lot.'), ('She loves <b>her dog</b>.', 'She loves it.'), ('We visit <b>our grandparents</b> every month.', 'We visit them every month.'),
        ('Do you know <b>Tom and me</b>?', 'Do you know us?'), ('I often call <b>my brother</b>.', 'I often call him.'), ('He hates <b>the neighbours</b>.', 'He hates them.')], arrow=' →<br>'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('I like to swimming.', 'I like swimming.'), ('She loves he very much.', 'She loves him very much.'), ('We hate waiting they.', 'We hate waiting for them.'),
        ('I no like football.', "I don't like football."), ('She likes dance.', 'She likes dancing.'), ('Give the book to I.', 'Give the book to me.'), ('Me like pizza.', 'I like pizza.')],
            stage='Challenge', tip=TRAPS + 'After <i>like / love / hate</i> use the <i>-ing</i> form (<i>I love dancing</i>). After a verb or preposition use an <u>object</u> pronoun (<i>him, her, me</i>), not a subject pronoun.'),
    grid('Your likes', 'Write a sentence about you with <i>like, love, don\'t like</i> or <i>hate</i> + <i>-ing</i>.', ['Activity', 'Your sentence'], [
        ['cooking', ''], ['getting up early', ''], ['watching films', ''], ['shopping', ''], ['waiting for the bus', ''], ['reading', '']],
         'Personal answers. Check: <i>I love cooking. / I hate getting up early.</i> (verb + -ing)', 6),
    write('Likes and dislikes', 'Write 5 sentences about what you and a friend like and hate. Use <i>-ing</i> and at least two object pronouns.', 5,
          "I love cooking and my friend Ana loves eating! I like her a lot. She hates getting up early, but I like running in the morning. We both love watching films, so we watch them together every Friday.", 8),
], cando=['I can say what I like, love and hate with a verb + <i>-ing</i>.', 'I can spell the <i>-ing</i> forms correctly.', 'I can use <i>me, you, him, her, it, us, them</i>.'])

# ------------------------------------------------------------------ 5.2
sheet(P + '02-grammar-countable-uncountable', *MOD, 'Grammar', 'Countable/Uncountable, how much/many &amp; would like', 2, I, [
    sort('Countable or uncountable?', 'Write each word in the correct column.', None, {
        'Countable (C)': ['apple', 'egg', 'banana', 'potato'], 'Uncountable (U)': ['rice', 'water', 'bread', 'cheese']}, stage='Warm-up',
         tip='<strong>Countable</strong> = you can count them (<i>two apples</i>). <strong>Uncountable</strong> = you can\'t (<i>two rices</i> ✗).'),
    circle('much, many, a / an or some?', 'Circle the correct word.', [
        'How {much|many*} apples do we need?', "There isn't {much*|many} milk left.", "She's got {much|a lot of*} friends at school.", 'How {much*|many} sugar do you want?',
        "I'd like {a|some*} water, please.", 'Can I have {an*|some} apple?', "We haven't got {many*|much} eggs.", 'There is {a|some*} cheese in the fridge.'], stage='Practice'),
    dialog('In a restaurant', 'Complete the dialogue with <i>would like</i> (or <i>\'d like</i>).', [
        ('Waiter', 'Good evening! What [would] you [like] to drink?'), ('Customer', 'I [would|\'d] like a glass of orange juice, please.'),
        ('Waiter', 'And what would you like [to] eat?'), ('Customer', 'I [would|\'d] like the chicken salad, thanks.'), ('Waiter', '[Would] you like some bread with it?'), ('Customer', 'Yes, please. And a bottle of water.')]),
    order('Order the words', None, [
        ('like / you / What / would / to / drink / ?', 'What would you like to drink?'), ("I'd / coffee / a / like / please", "I'd like a coffee, please."),
        ('How / do / want / sugar / you / much / ?', 'How much sugar do you want?'), ('There / many / aren\'t / eggs', "There aren't many eggs."), ('you / some / Would / tea / like / ?', 'Would you like some tea?')]),
    match('Question and answer', 'Draw a line from each question to its best answer.', [
        ('What would you like?', "I'd like a sandwich, please."), ('How much milk do you want?', 'Just a little, please.'), ('Would you like some tea?', 'Yes, please.'),
        ('How many eggs have we got?', 'Six.'), ('Would you like a coffee?', 'No, thank you.')]),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('How much apples do we need?', 'How many apples do we need?'), ('I would to like a coffee.', "I'd like a coffee."), ('She would likes tea.', 'She would like tea.'),
        ('There are many milk.', 'There is a lot of milk. / There is much milk.'), ('Do you would like some water?', 'Would you like some water?'), ('I want a water, please.', "I'd like some water, please.")],
            stage='Challenge', tip=TRAPS + '<i>would like</i> never changes (no <i>-s</i>, no <i>to</i> after <i>would</i>) and questions are <i>Would you like…?</i> (no <i>do</i>). <i>Water, milk, rice</i> have no plural and no <i>a</i>.'),
    cloze('Shopping list', 'Complete with <i>much, many, a lot of, some</i> or <i>any</i>.', [
        'We need to go shopping. How [many] eggs have we got? Only two. And there isn\'t [much] milk. Can you get [some] bread, too? We have [a lot of] pasta, but we haven\'t got [any] rice. How [much] money do you need?'],
          bank='much · many · a lot of · some · any'),
    write('Order your own meal', 'Write a short dialogue (4–6 lines) in a café. Use <i>would like</i> and <i>how much / how many</i>.', 6,
          "— Good morning! What would you like? — I'd like a coffee and a toast, please. — How much sugar would you like? — Just a little, thanks. — Would you like some jam with the toast? — Yes, please. How much is it? — Four euros.", 8),
], cando=['I can say if a noun is countable or uncountable.', 'I can use <i>much, many, a lot of, some, any</i>.', 'I can order politely with <i>would like</i>.'])

# ------------------------------------------------------------------ 5.3
sheet(P + '03-vocabulary-food-freetime', *MOD, 'Vocabulary', 'Food, Free Time &amp; play/go/do', 3, I, [
    sort('Classify the food', 'Write each word in the correct group.', None, {
        'Fruit': ['apple', 'banana'], 'Meat / Fish': ['chicken', 'fish'], 'Drinks': ['milk', 'orange juice'], 'Other': ['rice', 'carrot']}, stage='Warm-up'),
    wordsearch('Food word search', 'Find the food words in the grid.', ['bread', 'cheese', 'chicken', 'rice', 'fish', 'milk', 'apple', 'banana'], size=11),
    fill('play, go or do?', 'Complete with the correct verb.', [
        '[play] football', '[go] swimming', '[do] yoga', '[play] the guitar', '[go] cycling', '[play] chess', '[do] exercise', '[play] tennis'], cols=2, bank='play · go · do', stage='Practice',
         tip='<strong>play</strong> + games and sports with a ball; <strong>go</strong> + <i>-ing</i> activities; <strong>do</strong> + exercise or activities without a ball (<i>yoga</i>).'),
    cross('Free time crossword', 'Complete the crossword.', [('TENNIS', 3, 0, 'A'), ('GUITAR', 0, 0, 'D'), ('CHESS', 0, 5, 'D'), ('RUNNING', 1, 2, 'D')],
          {'TENNIS': 'You play it with a racket and a ball.', 'GUITAR': 'A musical instrument with six strings.', 'CHESS': 'A board game with a king and a queen.', 'RUNNING': 'You go ___ in the park in the morning (-ing form).'}),
    circle('Odd one out', 'Circle the word that doesn\'t belong.', [
        '{apple|banana|orange|chicken*}', '{football|chess|swimming|rice*}', '{milk|juice|water|bread*}', '{carrot|potato|tomato|cheese*}', '{yoga|tennis|cycling|fish*}', '{breakfast|lunch|dinner|guitar*}'], sep=' — ', stage='Challenge'),
    circle('play, go or do?', 'Circle the correct verb.', [
        'I {play*|go|do} basketball on Saturdays.', 'My sister {plays|goes*|does} swimming every week.', 'We {play|go|do*} yoga in the morning.', 'He {plays*|goes|does} the piano very well.',
        'They {play|go*|do} cycling in the mountains.', 'Do you {play|go|do*} any exercise?'], cols=2),
    cloze('Free time', 'Complete the text with words from the box.', [
        'In my free time I [play] tennis with my brother. On Sundays we [go] cycling in the park. I also [do] yoga twice a week. For breakfast I [have] toast and orange [juice]. My favourite [food] is pasta with cheese.'],
          bank='play · go · do · have · juice · food'),
    write('Food and free time', 'Write 5 sentences about your favourite food and what you do in your free time.', 5,
          'My favourite food is pasta with cheese. I also love fruit, especially bananas. In my free time I play tennis and I go cycling on Sundays. I sometimes do yoga at home. I never play chess.', 8),
], cando=['I can name common foods and drinks.', 'I can use <i>play / go / do</i> with activities.', 'I can talk about my free time.'])

# ------------------------------------------------------------------ 5.4
RT = reading('<strong>Toast with jam — $3</strong> &nbsp;·&nbsp; <strong>Eggs and bacon — $6</strong> &nbsp;·&nbsp; <strong>Pancakes with honey — $5</strong> &nbsp;·&nbsp; <strong>Orange juice — $2</strong> &nbsp;·&nbsp; <strong>Coffee — $2.50</strong> &nbsp;·&nbsp; <strong>Fruit salad — $4</strong>', head='Café Sol — Breakfast Menu') + reading(
    '<strong>Ana (Spain):</strong> I usually have toast with tomato and olive oil, and a coffee.', '<strong>Kenji (Japan):</strong> I have rice, grilled fish and miso soup — it\'s a savoury start to the day!',
    '<strong>Priya (India):</strong> I love a plate of paratha (fried bread) with yoghurt.', '<strong>Tom (England):</strong> I have cereal with milk, or sometimes eggs and bacon at the weekend.', head='Breakfast around the world')
sheet(P + '04-reading-breakfast-menu', *MOD, 'Reading', 'Menu &amp; Breakfast Around the World', 4,
      'A menu is a <strong>document</strong>, not a paragraph: look for words and numbers, don\'t read every word. Then do the exercises.', [
    mcq('Menu questions', 'Circle A, B or C.', [
        ('What is the most expensive item?', ['Eggs and bacon', 'Pancakes with honey', 'Fruit salad'], 0), ('What is the cheapest drink?', ['Coffee', 'Orange juice', 'Fruit salad'], 1),
        ('How much is a coffee and a toast with jam together?', ['$5', '$5.50', '$6'], 1), ('Which food is sweet?', ['Eggs and bacon', 'Pancakes with honey', 'Coffee'], 1),
        ('How much is a fruit salad?', ['$3', '$4', '$5'], 1)], cols=1, stage='Understanding'),
    match('Who has what?', 'Draw a line from each person to their breakfast.', [
        ('Ana', 'Toast with tomato'), ('Kenji', 'Rice, fish and soup'), ('Priya', 'Fried bread with yoghurt'), ('Tom', 'Cereal with milk')]),
    tf('True or False?', None, [
        ('Kenji has a sweet breakfast.', False, 'savoury'), ('Tom sometimes has eggs and bacon at the weekend.', True, None), ('Priya has toast for breakfast.', False, 'paratha (fried bread)'),
        ('Ana drinks coffee.', True, None), ('Orange juice costs $3.', False, '$2'), ('Ana is from India.', False, 'Spain'), ('Pancakes with honey cost $5.', True, None), ('Tom is from England.', True, None)]),
    fill('How much is it?', 'Use the menu to complete the bill.', [
        'Pancakes with honey + Orange juice = $[7]', 'Eggs and bacon + Coffee = $[8.50]', 'Toast with jam + Fruit salad = $[7]', 'Two coffees = $[5]', 'Fruit salad + Orange juice + Coffee = $[8.50]'], stage='Using the language'),
    rewrite('Answer the questions', 'Write full sentences.', [
        ('What does Ana usually have for breakfast?', 'She usually has toast with tomato and olive oil, and a coffee.'), ('Where is Kenji from?', "He's from Japan."),
        ("What does Priya love?", 'She loves a plate of paratha with yoghurt.'), ('What does Tom have at the weekend?', 'He sometimes has eggs and bacon.'), ('How much is the orange juice?', "It's $2.")]),
    cloze('Summary', 'Complete the summary with words from the box.', [
        'Ana is from [Spain] and she has [toast] with tomato. Kenji [has] a savoury breakfast with rice and [fish]. Priya loves [paratha] with yoghurt. Tom has [cereal] with milk.'],
          bank='Spain · toast · has · fish · paratha · cereal'),
    mcq('Who…?', 'Circle the correct person.', [
        ('Who eats fish for breakfast?', ['Ana', 'Kenji', 'Tom'], 1), ('Who has yoghurt?', ['Priya', 'Tom', 'Kenji'], 0), ('Who has cereal?', ['Ana', 'Priya', 'Tom'], 2),
        ('Who drinks coffee?', ['Kenji', 'Ana', 'Priya'], 1)], cols=2),
    write('Your breakfast', 'Use the texts as a model. Write 5 sentences: what you have for breakfast, what you drink, and what you like at the weekend.', 5,
          "I usually have toast with jam and a coffee for breakfast. I never eat fish in the morning. At the weekend I sometimes have pancakes with honey. My brother loves cereal with milk.", 8),
], cando=['I can find information on a menu.', 'I can understand short texts about breakfasts.', 'I can describe my own breakfast.'], pre=RT)

# ------------------------------------------------------------------ 5.5
NOTE = reading('<strong>Hi Marta,</strong>', 'Would you like to come to my birthday party on Saturday? It starts at 6 pm at my house. There\'s pizza and music!', '<strong>See you soon,<br>Elena</strong>', head='A model note')
sheet(P + '05-writing-note-invitation', *MOD, 'Writing', 'A Note or Invitation', 5,
      'Today you write a short note to invite a friend. Look at the model note, practise the language, plan and write.', [
    match('Parts of a note', 'Match each part of the note with an example.', [
        ('Greeting', 'Hi Marta,'), ('Invitation', 'Would you like to come to my birthday party?'), ('Details', 'on Saturday at 6 pm at my house.'), ('Extra detail', "There's pizza and music!"), ('Closing', 'See you soon, Elena')], stage='Model note'),
    fill('Would you like to…?', 'Complete the invitations.', [
        '[Would] you like to come to the cinema?', 'Would you [like] to have dinner with us?', 'I\'d like [to] invite you to my party.', 'Would you like to [come] to my house on Friday?',
        'The party starts [at] 8 pm.', 'See you [on] Saturday!'], stage='Practice'),
    order('Order the words', None, [
        ('to / like / you / Would / come / ?', 'Would you like to come?'), ('my / It / at / starts / house / 6 pm / at', 'It starts at 6 pm at my house.'),
        ('invite / I\'d / to / you / like / my / party / to', "I'd like to invite you to my party."), ('soon / See / you', 'See you soon!'), ('on / is / The / party / Saturday', 'The party is on Saturday.')]),
    circle('Reply to the invitation', 'Circle the best reply.', [
        'Would you like to come to my party? — {Yes, I\'d love to!*|Yes, I like.}', 'Would you like to have lunch with us? — {No, thanks. I\'m busy.*|No, I don\'t like.}',
        'Would you like some cake? — {Yes, please.*|Yes, I want.}', 'Can you come on Friday? — {Sorry, I can\'t.*|Sorry, I don\'t.}', 'See you on Saturday! — {See you!*|Yes, I see.}', 'Thanks for the invitation! — {You\'re welcome.*|I\'m welcome.}']),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('Would you like come to my party?', 'Would you like to come to my party?'), ('I would to invite you.', "I'd like to invite you."), ('The party is in Saturday at 6.', 'The party is on Saturday at 6.'),
        ('Thank you for invite me.', 'Thank you for inviting me.'), ('Yes, I would like.', "Yes, I'd love to."), ('Do you would like to come?', 'Would you like to come?')],
            stage='Challenge', tip=TRAPS + '<i>Would you like <u>to</u> come?</i> — <i>would</i> + <i>like to</i> + verb. Days take <i>on</i>, times take <i>at</i>.'),
    cloze('Complete the invitation', 'Complete the note with words from the box.', [
        'Hi Lucas, [Would] you like to come [to] the cinema [on] Friday? The film starts [at] 8 pm. Let\'s meet [at] the cinema. [See] you soon, Ana'],
          bank='Would · to · on · at · at · See'),
    grid('Plan your invitation', 'Write notes (words, not sentences).', ['Question', 'Your notes'], [
        ['Who are you inviting?', ''], ['What is the event?', ''], ['Day?', ''], ['Time and place?', ''], ['One extra detail (food, music…)?', ''], ['How do you finish?', '']], 'Personal answers.', 6),
    write('Write your note', 'Write an invitation of 25–35 words. Include a greeting, <i>Would you like to…?</i>, the day / time / place and a closing.', 6,
          "Hi Lucas, Would you like to come to my house on Saturday? We're having a barbecue at 2 pm. There's food and music! Please tell me if you can come. See you soon, Ana", 10),
], cando=['I can write a greeting and a closing for a short note.', 'I can invite someone with <i>Would you like to…?</i>', 'I can give the day, time and place of an event.'],
      checklist=['I wrote a greeting (<i>Hi …,</i>) and a closing (<i>See you soon,</i>).', 'I used <i>Would you like to…?</i> correctly.', 'I gave the day (<i>on</i>), the time (<i>at</i>) and the place.', 'I added one extra detail.', 'I wrote 25–35 words and checked my spelling.'], pre=NOTE)

# ------------------------------------------------------------------ 5.6
sheet(P + '06-review-module-5', *MOD, 'General Review', 'Module 5 Review — Likes &amp; Food', 6,
      'This is the review of Module 5. It uses only lessons 5.1–5.5: <i>like / love / hate + -ing</i>, object pronouns, countable / uncountable, <i>would like</i>, food, free time and invitations.', [
    cloze('Grammar cloze', 'Complete with <i>-ing</i>, an object pronoun, <i>much / many</i> or <i>would like</i>.', [
        'I love [cooking] (cook) for my friends. Yesterday I invited [them] (they) for dinner. I didn\'t have [much] (much / many) time, so I made something simple. "What [would] you [like] to drink?" I asked [them]. They said they would [like] some orange juice.'], stage='Grammar'),
    circle('Circle the correct word', None, [
        'She likes {swim|swimming*}.', 'I love {he|him*}.', 'How {much*|many} water do you drink?', '{Would you like*|Do you would like} some tea?', 'We haven\'t got {many*|much} eggs.', 'I {play|go*|do} swimming on Sundays.']),
    match('Vocabulary: food and free time', 'Draw a line from each word to its group.', [
        ('chess', 'You play it.'), ('bread', 'Uncountable food.'), ('banana', 'Fruit.'), ('swimming', 'You go swimming (not do / play).'), ('chicken', 'Meat.'), ('yoga', 'You do it.')], stage='Vocabulary'),
    cross('Review crossword', 'Complete the crossword.', [('CHEESE', 3, 0, 'A'), ('COFFEE', 3, 0, 'D'), ('EGG', 3, 2, 'D'), ('SOUP', 3, 4, 'D')],
          {'CHEESE': 'Yellow food made from milk.', 'COFFEE': 'A hot drink with caffeine.', 'EGG': 'A chicken lays it.', 'SOUP': 'A hot liquid food you eat with a spoon.'}),
    mcq('Mini-reading', 'Read the text. Circle A, B or C.', [
        ('What does the writer usually order?', ['Eggs and toast', 'Pancakes with honey', 'A sandwich'], 1), ('Why does the friend order something different?', ["She doesn't like pancakes", 'She hates sweet breakfasts', "She's not hungry"], 1),
        ('When do they go to the café?', ['On Saturday mornings', 'On Sunday mornings', 'Every day'], 1)], cols=1, stage='Reading and writing',
        pre=reading('My favourite café has the best pancakes in town! I usually order pancakes with honey and a coffee. My friend hates sweet breakfasts, so she always has eggs and toast instead. We both love going there on Sunday mornings.')),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('I like to swimming.', 'I like swimming.'), ('She loves he.', 'She loves him.'), ('How much apples are there?', 'How many apples are there?'), ('I would to like a coffee.', "I'd like a coffee."),
        ('The party is in Saturday.', 'The party is on Saturday.'), ('Would you like come?', 'Would you like to come?')]),
    order('Order the words', None, [
        ("like / I'd / water / some", "I'd like some water."), ('to / come / Would / like / you / ?', 'Would you like to come?'), ('hates / She / up / getting / early', 'She hates getting up early.'),
        ('How / do / much / need / you / milk / ?', 'How much milk do you need?'), ('visit / We / them / every / Sunday', 'We visit them every Sunday.')]),
    write('A note', 'Write a short note inviting a friend for breakfast. Include the day, time and place (25–30 words).', 5,
          "Hi Pablo, Would you like to have breakfast with me on Sunday? We can meet at Café Sol at 10 am. They have great pancakes! See you soon, Marta", 10),
], cando=['I can use <i>like / love / hate + -ing</i> and object pronouns.', 'I can use countable and uncountable nouns and <i>would like</i>.', 'I can talk about food and free time, and write an invitation.'])
