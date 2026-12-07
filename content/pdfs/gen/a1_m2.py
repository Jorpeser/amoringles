import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../../scripts'))
from ws import *

I = "The exercises get harder step by step. Do them <strong>without</strong> looking at the lesson, then check the answer key and write your score in each box."
MOD = ('A1', 2, 'People &amp; Things')
P = 'a1/m2/'

# ------------------------------------------------------------------ 2.1
sheet(P + '01-grammar-articles-plurals', *MOD, 'Grammar', 'a/an, Plurals &amp; this/that/these/those', 1, I, [
    fill('a or an?', 'Write a or an before each word. Think about the <em>sound</em>, not the letter.', [
        '[an] apple', '[a] book', '[an] umbrella', '[an] orange', '[a] university',
        '[an] hour', '[a] dog', '[an] egg', '[a] car', '[an] idea'], cols=2, stage='Warm-up',
         tip='<strong>Sound, not letter!</strong> <i>an</i> before a vowel <em>sound</em>: <i>an hour</i> (the h is silent); <i>a</i> before a consonant sound: <i>a university</i> (it starts with /yu/).'),
    sort('Which plural?', 'Write each plural in the correct column.', None, {
        '+ s': ['cats', 'books', 'dogs'], '+ es': ['boxes', 'buses', 'watches'],
        'y → ies': ['cities', 'babies', 'countries'], 'irregular': ['children', 'men', 'women', 'people']}),
    circle('this, that, these or those?', 'Circle the correct word. The clue in brackets helps you.', [
        '{This*|These} is my phone. (near, one)', '{That|Those*} are my shoes over there. (far, many)',
        '{This|These*} are my keys here on the table. (near, many)', '{That*|Those} is my car, the red one. (far, one)',
        'Who is {that*|those} man at the door? (far, one)', 'I like {this|these*} flowers in my hand. (near, many)',
        '{That|Those*} mountains are very high. (far, many)', 'Is {this*|these} your umbrella here? (near, one)'], stage='Practice'),
    rewrite('Spanish speakers\' traps', 'Each sentence has one mistake. Write the correct sentence.', [
        ('I have a umbrella.', 'I have an umbrella.'), ('She is an teacher.', 'She is a teacher.'),
        ('Two childs are in the park.', 'Two children are in the park.'), ("I'm student.", "I'm a student."),
        ('This are my friends.', 'These are my friends.'), ('My brother is at an university.', 'My brother is at a university.'),
        ('Three womans are here.', 'Three women are here.'), ('I have two cat.', 'I have two cats.')],
        tip='<strong>Watch out!</strong> In Spanish we say "soy estudiante" (no article), but English needs <i>a / an</i> before a job. And English adds <i>-s</i> to the noun after a number: <i>two cats</i>.'),
    cloze('Look at my desk!', 'Write <i>a</i>, <i>an</i> or the plural of the word in brackets (the last gap needs this / that / these / those).', [
        'Look at my desk! There\'s [a] laptop, two [pens] (pen) and three [books] (book). Next to the desk there are [boxes] (box) full of old [photos] (photo). On the wall there\'s [an] old map and [a] clock. And [these] are my keys — on the desk!']),
    rewrite('Singular ↔ plural', 'Change the sentence from singular to plural.', [
        ('This is a book.', 'These are books.'), ('That is a city.', 'Those are cities.'), ('This is a child.', 'These are children.'),
        ('That is a bus.', 'Those are buses.'), ('This is an egg.', 'These are eggs.'), ('That is a woman.', 'Those are women.')],
        example='That is a watch. → <u>Those are watches.</u>', stage='Challenge'),
    dialog('In the shop', 'Complete the conversation with this, that, these, those, a, an or is/are.', [
        ('Assistant', 'Good morning! Can I help you?'),
        ('Customer', 'Yes, please. I like [that] umbrella over there. How much [is] it?'),
        ('Assistant', "It's ten euros. And we've got [an] umbrella in blue, too."),
        ('Customer', 'Great. And how much [are] those shoes?'),
        ('Assistant', '[These] shoes here? They\'re thirty euros.'),
        ('Customer', "Perfect! I'll take the umbrella and the shoes. Have you got [a] bag for them?")]),
    write('Your room', 'Write 4–5 sentences about your desk or your room. Use <i>a / an</i>, plurals and <i>this / that / these / those</i>.', 5,
          'This is my desk. There\'s a laptop and two books on it. That is my bed over there. Those are my shoes under the bed. There\'s an old lamp next to the bed.', 8),
], cando=['I can choose <i>a</i> or <i>an</i> by the sound of the next word.', 'I can make regular and irregular plurals.', 'I can use <i>this / that / these / those</i> for near and far, one and many.'])

# ------------------------------------------------------------------ 2.2
sheet(P + '02-grammar-possessives-have-got', *MOD, 'Grammar', 'Possessive Adjectives, \'s &amp; have got', 2, I, [
    fill('Possessive adjectives', 'Complete with a word from the box.', [
        'I love [my] new phone. (I)', 'She lives with [her] parents. (she)', 'The dog is asleep in [its] bed. (the dog)',
        'We invited [our] neighbours to the party. (we)', 'Is this [your] umbrella? (you)', 'Tom and Ana sold [their] car. (Tom and Ana)',
        'He is washing [his] hands. (he)', 'My sister and I love [our] grandmother. (my sister and I)'],
         bank='my · your · his · her · its · our · their', stage='Warm-up'),
    match("Say it with 's", 'Draw a line from each phrase to the same idea with the possessive <i>\'s</i>.', [
        ('the car of John', "John's car"), ('the bag of my sister', "my sister's bag"), ('the house of my parents', "my parents' house"),
        ('the toys of the children', "the children's toys"), ('the husband of Carla', "Carla's husband"), ('the dog of my brother', "my brother's dog")]),
    circle("'s or s'?", 'Circle the correct form.', [
        "This is my {sister's*|sisters'} room. (one sister)", "These are my {parents'*|parent's} keys.", "The {children's*|childrens'} toys are here.",
        "{Anas'|Ana's*} brother is a doctor.", "My {grandparents'*|grandparent's} house is small.", "Is this your {father's*|fathers'} car?"], stage='Practice'),
    grid('Have got: positive, negative, question', 'Complete the table. Use short forms (\'ve, \'s, haven\'t, hasn\'t).', ['Positive (+)', 'Negative (−)', 'Question (?)'], [
        ["I've got a sister.", '', ''], ['', "She hasn't got a car.", ''], ['', '', 'Have they got two dogs?'],
        ["He's got a laptop.", '', ''], ['', "We haven't got a garden.", ''], ['', '', 'Has your mother got a brother?']],
         ["Row 1: I haven't got a sister. / Have I got a sister? (Have you got a sister?)", "Row 2: She's got a car. / Has she got a car?", "Row 3: They've got two dogs. / They haven't got two dogs.",
          "Row 4: He hasn't got a laptop. / Has he got a laptop?", "Row 5: We've got a garden. / Have we got a garden?", "Row 6: Your mother's got a brother. / Your mother hasn't got a brother."], 12),
    fill('Short answers', 'Complete the short answers.', [
        'Have you got a pet? (✓) — Yes, I [have].', 'Has she got a car? (✗) — No, she [hasn\'t].', 'Have they got a dog? (✓) — Yes, they [have].',
        'Has your brother got a girlfriend? (✗) — No, he [hasn\'t].', 'Have we got homework? (✓) — Yes, we [have].', 'Has it got four legs? (✓) — Yes, it [has].'], cols=1),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('Do you have got a car?', 'Have you got a car?'), ('She have got two sisters.', 'She has got two sisters.'),
        ("I've got 20 years.", "I'm 20 (years old)."), ('This is the bag of my sister.', "This is my sister's bag."),
        ('Is this you umbrella?', 'Is this your umbrella?'), ('He has got not a car.', "He hasn't got a car."), ('Maria loves his brother.', 'Maria loves her brother.')],
        stage='Challenge', tip='<strong>Watch out!</strong> <i>Have got</i> makes questions and negatives <u>without do</u>. Age is always <i>be</i>. And <i>his / her</i> depend on the owner, not on the thing.'),
    cloze('My family', 'Write a possessive adjective (my, her…) or the correct form of <i>have</i> (the word <i>got</i> is already there).', [
        'This is [my] family. This is [my] mother, Carla, and this is [her] husband, my father. My parents [have] got three children. My brother [has] got a wife and two kids. [Their] names are Leo and Mia. We [haven\'t] got a dog, but we\'ve got two cats.']),
    write('My family', 'Write 5 sentences about your family or a friend\'s family. Use possessive adjectives, <i>\'s</i> and <i>have got</i>.', 5,
          'My family is small. I\'ve got one brother. His name is Diego and he\'s 19. My mother\'s sister is my aunt Rosa. She\'s got two children, so I\'ve got two cousins. We haven\'t got a dog, but we\'ve got a cat.', 8),
], cando=['I can use <i>my, your, his, her, its, our, their</i> correctly.', "I can say who owns something with <i>'s</i>.", 'I can use <i>have got</i> in sentences, questions and short answers.'])

# ------------------------------------------------------------------ 2.3
sheet(P + '03-vocabulary-family-objects', *MOD, 'Vocabulary', 'Family, Objects, Colours &amp; Opposites', 3, I, [
    match('Family words', 'Draw a line from each family word to its meaning.', [
        ('grandfather', 'your mother\'s or father\'s father'), ('aunt', 'your father\'s or mother\'s sister'), ('cousin', 'your aunt\'s son or daughter'),
        ('niece', 'your brother\'s daughter'), ('husband', 'the man a woman is married to'), ('grandparents', 'your parents\' parents')], stage='Warm-up'),
    wordsearch('Family word search', 'Find the family words in the grid. They go across → or down ↓ or diagonally ↘.', ['aunt', 'uncle', 'cousin', 'nephew', 'niece', 'husband', 'parents', 'daughter'], size=12),
    fill('What is it?', 'Read the description and write the object. Use the words in the box.', [
        'You use it to open a door. → [key]', 'You wear it on your wrist to see the time. → [watch]', 'You sit on it at a desk. → [chair]',
        'You use it to call people and take photos. → [phone]', 'You open it when it rains. → [umbrella]', 'You use it to read at night. → [lamp]'],
         bank='key · watch · chair · phone · umbrella · lamp · laptop · sofa', stage='Practice'),
    match('Opposites', 'Draw a line from each adjective to its opposite.', [
        ('big', 'small'), ('old', 'new'), ('clean', 'dirty'), ('expensive', 'cheap'), ('heavy', 'light'), ('tall', 'short')]),
    sort('Sort the words', 'Write each word in the correct column.', None, {
        'Family': ['uncle', 'cousin', 'niece'], 'Objects': ['lamp', 'key', 'desk'], 'Colours': ['green', 'orange', 'purple'], 'Adjectives': ['heavy', 'cheap', 'dirty']}),
    cross('Objects crossword', 'Complete the crossword with objects from the lesson.', [
        ('UMBRELLA', 4, 0, 'A'), ('TABLE', 2, 2, 'D'), ('LAMP', 4, 5, 'D'), ('WATCH', 3, 7, 'D')],
          {'UMBRELLA': 'You open it when it rains.', 'TABLE': 'You eat at it. It has four legs.', 'LAMP': 'It gives you light.', 'WATCH': 'You wear it on your wrist.'}, stage='Challenge'),
    circle('Odd one out', 'Circle the word that doesn\'t belong in each group.', [
        '{chair|table|sofa|brother*}', '{mother|cousin|lamp*|uncle}', '{red|blue|book*|green}', '{phone|laptop|key|grandmother*}',
        '{big|small|clean|parents*}', '{aunt|niece|nephew|desk*}'], sep=' — '),
    write('My room', 'Describe your room or a room you know in 4–5 sentences. Name some objects, say their colours and use adjectives (big, old, new, cheap…).', 5,
          'My room is small but nice. There\'s a big blue bed and an old brown desk. On the desk there\'s a new laptop and a small green lamp. The chair is red and it\'s very light.', 8),
], cando=['I can name family members and say how they are related.', 'I can name everyday objects and their colours.', 'I can use opposites: big/small, old/new, clean/dirty…'])

# ------------------------------------------------------------------ 2.4
TEXT = reading(
    "Hello! Let me tell you about my family. There are five of us: my parents, my brother, my sister and me. My father, Marco, is 45 and he's an engineer. My mother, Elena, is 42 and she's a teacher at a primary school. My older brother, Diego, is 19. He's got a girlfriend and he's a student at university. My younger sister, Sara, is only 10, and she's still at school.",
    "We've got a small dog called Rocky. He's black and white, and he's very friendly. Every Sunday, my whole family has lunch together at my grandparents' house. My grandmother cooks amazing food, and my grandfather always tells funny stories.", head='My Family')
sheet(P + '04-reading-my-family', *MOD, 'Reading', 'My Family', 4,
      'Read the text <strong>once</strong> for the general idea. Then do the exercises, going back to the text to find each answer.', [
    mcq('Choose the correct answer', 'Circle A, B or C.', [
        ('How many people are in the family?', ['Four', 'Five', 'Six'], 1), ("What is the writer's mother's job?", ['Engineer', 'Student', 'Teacher'], 2),
        ('Diego is…', ['at university', 'at primary school', 'a teacher'], 0), ('What colour is Rocky?', ['Black', 'Black and white', 'Brown'], 1),
        ('Where does the family have lunch on Sundays?', ['At home', "At the grandparents' house", 'In a restaurant'], 1)], cols=1, stage='Understanding'),
    tf('True or False?', None, [
        ('Sara is older than Diego.', False, 'she is 10, he is 19'), ('The family has lunch together every Sunday.', True, None), ('Rocky is a cat.', False, 'a dog'),
        ('The grandmother tells funny stories.', False, 'the grandfather'), ('Marco is 42.', False, 'he is 45'), ('Diego has got a girlfriend.', True, None),
        ('The writer has two brothers.', False, 'one brother and one sister'), ('Elena is a teacher.', True, None)]),
    grid('Who is who?', 'Complete the table with information from the text.', ['Name', 'Age', 'Job / Studies'], [
        ['Marco', '', ''], ['Elena', '', ''], ['Diego', '', ''], ['Sara', '', '']],
         ['Marco: 45, engineer', 'Elena: 42, (primary school) teacher', 'Diego: 19, student (at university)', 'Sara: 10, (still) at school / primary school'], 8),
    rewrite('Find the word', 'Find a word or phrase <em>in the text</em> that matches the meaning.', [
        ('A meal in the middle of the day →', 'lunch'), ('A person who designs roads, machines or buildings →', 'engineer'),
        ("Your mother's and father's parents →", 'grandparents'), ('A young woman in a romantic relationship with a man →', 'girlfriend'),
        ('School for children aged about 6 to 11 →', 'primary school')], arrow=' '),
    rewrite('Answer the questions', 'Write full sentences.', [
        ('How old is Diego?', "He's 19. / Diego is 19."), ("What's Rocky's colour?", "He's black and white."),
        ('Where does the family have lunch on Sundays?', "At the grandparents' house."), ('What does the grandmother do?', 'She cooks amazing food.'),
        ('How old is Sara?', "She's 10. / Sara is 10."), ('Has Diego got a girlfriend?', 'Yes, he has.')], stage='Using the language'),
    rewrite('Correct the sentences', 'Each sentence has one mistake. Write the correct sentence.', [
        ('Marco is a teacher.', 'Marco is an engineer.'), ('Elena is 45.', 'Elena is 42.'), ('Sara is at university.', 'Sara is at school (primary school).'),
        ('Rocky is brown.', 'Rocky is black and white.'), ('The family has dinner on Saturdays.', 'The family has lunch on Sundays.')]),
    match('Who is it?', 'Draw a line from each description to the person or animal.', [
        ("He's an engineer.", 'Marco'), ("She's a primary school teacher.", 'Elena'), ("He's a student at university.", 'Diego'),
        ("She's still at school.", 'Sara'), ("He's black and white and very friendly.", 'Rocky'), ('She cooks amazing food.', 'the grandmother')]),
    write('Your family', 'Use the text as a model. Write 5 sentences about your own family: how many people, names, ages, jobs.', 5,
          "There are four of us: my parents, my sister and me. My father, Luis, is 50 and he's a driver. My mother, Ana, is 47 and she's a nurse. My sister, Clara, is 14 and she's at school. We've got a cat called Misi.", 8,)
], cando=['I can find specific information in a short text about a family.', 'I can say who is who, their age and job.', 'I can write about my own family using the text as a model.'], pre=TEXT)

# ------------------------------------------------------------------ 2.5
sheet(P + '05-writing-describe-a-person', *MOD, 'Writing', 'Describe a Person', 5,
      'Today you write a description. First practise the tools (<i>have got</i>, <i>be</i>, <i>very / quite / a bit</i>, <i>and / but</i>), then plan, then write.', [
    fill('and or but?', 'Complete each sentence with <i>and</i> or <i>but</i>.', [
        "She's got long hair [and] brown eyes.", "He's very kind [but] a bit shy.", 'My mother is strict [but] very fair.', "They are twins [but] they don't look the same.",
        "My brother is tall [and] funny.", "I like tea [but] I don't like coffee."], stage='Warm-up',
         tip='<strong>and</strong> adds similar ideas. <strong>but</strong> contrasts different ideas: <i>kind but shy</i>.'),
    circle('have got or be?', 'Circle the correct verb: <i>have got</i> (hair, eyes) or <i>be</i> (height, age, personality).', [
        "She {'s got*|is} long black hair.", "He {'s got|is*} very tall.", "My friend {'s got*|is} blue eyes.", "Her teacher {'s got|is*} strict but fair.",
        "My father {'s got|is*} 45 years old.", "The baby {'s got*|is} brown hair."]),
    sort('Appearance or personality?', 'Write each word in the correct column.', None, {
        'Appearance': ['tall', 'blonde', 'short', 'long hair'], 'Personality': ['kind', 'funny', 'shy', 'strict', 'generous']}, stage='Practice'),
    order('Order the words', 'Write a correct sentence.', [
        ('got / She\'s / short / hair / black', "She's got short black hair."), ('is / very / My / friend / funny', 'My friend is very funny.'),
        ('a / He / bit / is / shy', 'He is a bit shy.'), ('quite / She / tall / is', 'She is quite tall.'), ('eyes / got / has / He / green', 'He has got green eyes.')]),
    rewrite('Join the sentences', 'Join each pair of sentences with <i>and</i> or <i>but</i>.', [
        ("She's tall. She's got brown eyes. (and)", "She's tall and she's got brown eyes."), ("He's kind. He's a bit shy. (but)", "He's kind but a bit shy."),
        ("My sister is funny. She is generous. (and)", 'My sister is funny and generous.'), ("My mother is strict. She is very fair. (but)", 'My mother is strict but very fair.'),
        ("He's got short hair. He's got a big smile. (and)", "He's got short hair and a big smile.")]),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('My sister has the hair long.', "My sister has got long hair."), ('She has 23 years.', "She's 23 (years old)."), ('He is got brown eyes.', "He's got brown eyes."),
        ('Her hairs are black.', 'Her hair is black.'), ('He is very tall and have blue eyes.', "He is very tall and he has got blue eyes."), ("She's kind, but generous.", "She's kind and generous.")],
        stage='Challenge', tip='<strong>Watch out!</strong> <i>hair</i> is singular (<i>her hair is black</i>). Age and height use <i>be</i>; hair and eyes use <i>have got</i>.'),
    grid('Plan your description', 'Choose a person you know. Write notes (words, not full sentences).', ['Question', 'Your notes'], [
        ['Who is it?', ''], ['How old?', ''], ['Hair and eyes?', ''], ['Height?', ''], ['Personality (2–3 adjectives)?', ''], ['What does he / she like?', '']],
         'Personal answers.', 6),
    write('Write your description', 'Use your notes. Write 5–6 sentences with <i>have got</i>, <i>be</i>, <i>very / quite / a bit</i>, and at least one <i>and</i> and one <i>but</i>.', 6,
          "This is my best friend, Julia. She's 23 years old. She's got short black hair and brown eyes, and she's quite tall. She's very funny and generous, but she's a bit disorganised! She loves dancing and she's got a beautiful voice.", 10),
], cando=['I can describe hair, eyes, height and age with <i>have got</i> and <i>be</i>.', 'I can use <i>very, quite, a bit</i> to describe personality.', 'I can join ideas with <i>and</i> and <i>but</i>.'],
      checklist=['I used <i>have got</i> for hair and eyes, and <i>be</i> for age, height and personality.', 'I used <i>very</i>, <i>quite</i> or <i>a bit</i>.', 'I used at least one <i>and</i> and one <i>but</i>.', 'I wrote 5–6 complete sentences, each with a subject.', 'I checked spelling and capital letters.'])

# ------------------------------------------------------------------ 2.6
sheet(P + '06-review-module-2', *MOD, 'General Review', 'Module 2 Review — People &amp; Things', 6,
      'This is the review of Module 2. It uses only lessons 2.1–2.5: <i>a/an</i>, plurals, <i>this/that</i>, possessives, <i>have got</i>, family, objects, colours and describing people.', [
    cloze('Grammar cloze', 'Write <i>a / an</i>, the plural of the word in brackets, <i>this / that / these / those</i>, a possessive adjective, or the correct form of <i>have</i>.', [
        'This is [a] photo of my family. These are [children] (child): my niece and my nephew. [Their] names are Leo and Mia. My sister [has] got two kids, and she loves being [a] mother. Look at [those] boxes (box) over there — they\'re full of old [photos] (photo) of my grandparents.'], stage='Grammar'),
    circle('Circle the correct word', None, [
        'My brother has {got*|have} a new bike.', 'This is {Ana\'s*|Anas\'} sister.', '{Has*|Have} your parents got a car?', 'We\'ve got {a|an*} old house.',
        '{These|Those*} are the mountains over there.', 'The dog is eating {its*|it\'s} dinner.']),
    match('Vocabulary: family and opposites', 'Draw a line from each word to its meaning.', [
        ('grandfather', 'your father\'s father'), ('cheap', 'opposite of expensive'), ('cousin', 'your aunt\'s child'), ('dirty', 'opposite of clean'),
        ('light', 'opposite of heavy'), ('nephew', 'your sister\'s son')], stage='Vocabulary'),
    cross('Review crossword', 'Complete the crossword.', [('COUSIN', 3, 0, 'A'), ('UNCLE', 3, 2, 'D'), ('NEPHEW', 3, 5, 'D'), ('CHEAP', 3, 0, 'D')],
          {'COUSIN': "Your aunt's son or daughter.", 'UNCLE': "Your father's brother.", 'NEPHEW': "Your brother's son.", 'CHEAP': 'Not expensive.'}),
    mcq('Mini-reading', 'Read the text. Circle A, B or C.', [
        ('How many cats has the grandmother got?', ['Two', 'Three', 'Four'], 1), ("Where is the grandfather's favourite chair?", ['In the kitchen', 'In the garden', 'Next to the window'], 2),
        ('What do the cousins do on Sundays?', ['They talk in the kitchen', 'They play in the garden', 'They look at photos'], 1)], cols=1,
        stage='Reading and writing', pre=reading("My grandparents' house is small but full of life. My grandmother has got three cats and a lot of old photos on the walls. My grandfather's favourite chair is next to the window. Every Sunday, all the cousins play in the garden while the adults talk in the kitchen.")),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('Do you have got a car?', 'Have you got a car?'), ("I'm 25 years.", "I'm 25 (years old)."), ('This is the car of my father.', "This is my father's car."),
        ('She is teacher.', 'She is a teacher.'), ('Two childs are here.', 'Two children are here.'), ('Her hairs are black.', 'Her hair is black.')]),
    order('Order the words', None, [
        ('got / has / sister / My / a / car', 'My sister has got a car.'), ("is / that / bag / Whose / ?", "Whose bag is that?"), ('are / those / my / shoes', 'Those are my shoes.'),
        ('eyes / blue / got / He\'s', "He's got blue eyes."), ('tall / quite / is / mother / Her', 'Her mother is quite tall.')]),
    write('Describe a family member', 'Describe a family member in 4–5 sentences. Use <i>have got</i>, <i>be</i> and one <i>and / but</i>.', 5,
          "This is my grandfather, Pedro. He's 78 years old. He's got white hair and green eyes. He's very kind and funny, but he's a bit strict. He loves telling stories.", 10),
], cando=['I can use articles, plurals, possessives and <i>have got</i>.', 'I can talk about family, objects and colours.', 'I can read a short text about a family and describe a person.'])
