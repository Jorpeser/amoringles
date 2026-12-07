import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../../scripts'))
from ws import *

I = "The exercises get harder step by step. Do them <strong>without</strong> looking at the lesson, then check the answer key and write your score in each box."
MOD = ('B1', 6, 'Defining the World')
P = 'b1/m6/'
TRAPS = '<strong>Watch out!</strong> '

# ------------------------------------------------------------------ 6.1
sheet(P + '01-grammar-relative-clauses', *MOD, 'Grammar', 'Defining Relative Clauses', 1, I, [
    fill('who, which, where or whose?', 'Complete with the correct relative pronoun.', [
        'That\'s the woman [who] helped me yesterday.', 'This is the café [where] we met for the first time.', 'I found the book [whose] cover was torn.', 'Have you seen the film [which] everyone is talking about?',
        'He is a man [who] never gives up.', 'That is the girl [whose] brother plays for Real Madrid.'], stage='Warm-up', cols=1,
         tip='<strong>who</strong> = people · <strong>which / that</strong> = things · <strong>where</strong> = places · <strong>whose</strong> = possession. If the pronoun is the <strong>object</strong> of the clause, we can omit it: <i>The book (that) I\'m reading is good.</i>'),
    rewrite('Join the sentences', 'Join each pair of sentences using a defining relative clause.', [
        ('I have a neighbour. She always waters my plants.', 'I have a neighbour who always waters my plants.'), ('This is the restaurant. We had our first date there.', 'This is the restaurant where we had our first date.'), ("That's the man. His car was stolen last week.", "That's the man whose car was stolen last week."),
        ('I bought a jacket. It was on sale.', 'I bought a jacket which / that was on sale.'), ('She is the teacher. I told you about her.', 'She is the teacher (who) I told you about.')], arrow=' →<br>'),
    circle('Can we omit it?', 'Can the pronoun be omitted?', [
        'The book that I\'m reading is fascinating. → {yes*|no}', 'The woman who called you is my sister. → {yes|no*}', 'The house which we visited is for sale. → {yes*|no}', 'The man who lives next door is a doctor. → {yes|no*}', 'The film that we saw was boring. → {yes*|no}'], cols=1, stage='Practice'),
    rewrite('Omit the pronoun', 'Rewrite each sentence omitting the pronoun if possible. If it\'s not possible, write <i>no change</i>.', [
        ("The book that I'm reading is fascinating.", "The book I'm reading is fascinating."), ('The woman who called you is my sister.', 'No change (who is the subject).'), ('The house which we visited last week is for sale.', 'The house we visited last week is for sale.'),
        ('The man who lives next door is a doctor.', 'No change (who is the subject).'), ('The film that we saw was boring.', 'The film we saw was boring.')], arrow=' →<br>'),
    match('Definitions', 'Draw a line from each word to its definition.', [
        ('a chef', 'a person who cooks food professionally'), ('a library', 'a place where you can borrow books'), ('a dictionary', 'a book which explains the meaning of words'), ('an orphan', 'a child whose parents are dead'), ('a bakery', 'a shop where bread is made and sold')], stage='Challenge'),
    order('Order the words', None, [
        ('woman / who / The / lives / is / next / door / a / nurse', 'The woman who lives next door is a nurse.'), ('where / This / is / café / we / met / the', 'This is the café where we met.'), ("whose / He's / the / boy / is / bike / stolen", "He's the boy whose bike was stolen."),
        ('which / I / the / liked / film / saw / we', 'I liked the film which we saw.'), ('whose / Is / she / the / name / girl / you / forgot / ?', 'Is she the girl whose name you forgot?')]),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('The man who he lives here is my uncle.', 'The man who lives here is my uncle.'), ('The book that I read it was good.', 'The book that I read was good.'), ('The woman which helped me was kind.', 'The woman who helped me was kind.'),
        ('This is the place where I was born there.', 'This is the place where I was born.'), ('The boy that his bike was stolen is my cousin.', 'The boy whose bike was stolen is my cousin.'), ('The film what I saw was great.', 'The film (that) I saw was great.')],
            tip=TRAPS + 'Do not repeat the object: <i>the book that I read <strong>it</strong></i> ✗. <i>cuyo</i> = <i>whose</i> (<i>whose bike</i>, not <i>that his bike</i>). <i>lo que</i> ≠ <i>what</i> after a noun: use <i>that / which</i>.'),
    write('Define something', 'Write 3 sentences defining people or places in your life using relative clauses.', 3,
          "My best friend is a person who always listens to me. My city is a place where there are many beaches. My grandmother is a woman whose recipes are famous in the whole family.", 8),
], cando=['I can use <i>who, which, where, whose</i> in defining relative clauses.', 'I can omit the pronoun when it is the object.', 'I can define people, things and places.'])

# ------------------------------------------------------------------ 6.2
sheet(P + '02-grammar-quantifiers-too-enough', *MOD, 'Grammar', 'Quantifiers &amp; too / enough', 2, I, [
    circle('Choose the correct quantifier', None, [
        'There are {a few*|a little} apples left in the fridge.', "I have {few|little*} free time these days — I'm very busy.", "She's got {many|much*} experience in this field.", 'We need {a few|a little*} more information before deciding.',
        "There aren't {many*|much} people here.", 'How {many|much*} money do you have?'], stage='Warm-up',
           tip='<strong>Countable</strong>: many, (a) few, fewer. <strong>Uncountable</strong>: much, (a) little, less. <strong>too</strong> + adjective (a problem); adjective + <strong>enough</strong> (what we need); <strong>too much / too many</strong> + noun.'),
    fill('too or enough?', 'Complete each sentence, paying attention to word order (<i>too + adjective</i>; <i>adjective + enough</i>).', [
        'This coffee is [too] hot to drink right now.', 'I\'m not tall [enough] to reach the top shelf.', 'He was [too] tired to finish the race.', 'Is this box big [enough] for all these books?', 'The film was [too] long — I fell asleep.', 'She isn\'t old [enough] to drive.'], long=True),
    match('Match the halves', 'Draw a line from each beginning to its ending.', [
        ('The water is too cold', 'to swim.'), ("I'm not strong enough", 'to lift this box.'), ('There are too many cars', 'in the city centre.'), ("We don't have enough chairs", 'for everybody.'), ('He has too much work', 'to go out tonight.')], stage='Practice'),
    rewrite('Correct the mistake', 'Each sentence has one mistake. Write the correct sentence.', [
        ('This exercise is enough easy for beginners.', 'This exercise is easy enough for beginners.'), ('There are too much people in this room.', 'There are too many people in this room.'), ("I don't have much friends here.", "I don't have many friends here."),
        ("It's too much hot today.", "It's too hot today."), ('I have few time.', 'I have little time. / I have very little time.')], arrow=' →<br>'),
    rewrite('Rewrite with too / enough', 'Rewrite each sentence with the word in brackets.', [
        ("The bag is so heavy that I can't carry it. (too)", "The bag is too heavy to carry."), ("He isn't tall, so he can't reach the shelf. (enough)", "He isn't tall enough to reach the shelf."), ("The soup is very hot; we can't eat it. (too)", "The soup is too hot to eat."),
        ("We have only a few chairs for ten people. (enough)", "We don't have enough chairs for ten people."), ("She's so young that she can't vote. (too)", "She's too young to vote.")], arrow=' →<br>', stage='Challenge'),
    cloze('Complete the text', 'Complete with words from the box.', [
        'I live in a small town. There aren\'t [many] shops, and there is [too] much traffic on weekends. I have [little] free time, but I have [a few] good friends. The flat is not big [enough] for a family, so we are looking for something bigger.'], bank='many · too · little · a few · enough'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('I have too much friends.', 'I have too many friends.'), ("It's enough big.", "It's big enough."), ('I have few money.', 'I have little money.'), ('There is too many noise.', 'There is too much noise.'),
        ('The coffee is very hot to drink.', 'The coffee is too hot to drink.'), ('I have many work.', 'I have a lot of work.')], tip=TRAPS + '<i>muy</i> ≠ <i>too</i>: <i>too</i> means "more than good". <i>enough</i> comes <strong>after</strong> the adjective. <i>much</i> is mostly used in negatives/questions: <i>a lot of</i> in positive sentences.'),
    write('About your life', 'Complete with true information using a quantifier or <i>too / enough</i>. Write 4 sentences.', 4,
          "I don't have enough time to see my friends. My city has too many cars. I have a few good friends and little free time. My flat is big enough for two people.", 8),
], cando=['I can use many, much, few, little correctly.', 'I can use <i>too</i> and <i>enough</i> with the right word order.', 'I can describe quantities in my life.'])

# ------------------------------------------------------------------ 6.3
sheet(P + '03-vocabulary-precise-descriptions', *MOD, 'Vocabulary', 'Precise Descriptions &amp; Definitions', 3, I, [
    rewrite('Complete the definitions', 'Complete each definition with a relative pronoun and finish the sentence.', [
        ('A dictionary is a book ___ ___.', 'A dictionary is a book which / that explains the meaning of words.'), ('A chef is a person ___ ___.', 'A chef is a person who cooks food professionally.'), ('A library is a place ___ ___.', 'A library is a place where you can borrow books.'),
        ('A pilot is someone ___ ___.', 'A pilot is someone who flies planes.'), ('A key is something ___ ___.', 'A key is something that opens a lock.')], arrow=' →<br>', stage='Warm-up'),
    match('Object and definition', 'Draw a line from each object to its definition.', [
        ('umbrella', 'Something you use to protect yourself from the rain.'), ('calendar', 'Something that shows the days and months of the year.'), ('thermometer', 'A device that measures temperature.'), ('compass', 'A tool that shows you which direction is north.'),
        ('microscope', 'An instrument that makes small things look bigger.'), ('ladder', 'A tool you climb to reach high places.')]),
    fill('Precise adjectives', 'Replace the basic adjective with a more precise one from the box.', [
        'The castle was very old. → The castle was [ancient].', 'The building was very big. → The building was [enormous].', 'She was very tired after the race. → She was [exhausted] after the race.', 'He was very happy with the results. → He was [delighted] with the results.',
        'The film was very good. → The film was [fantastic].', 'The room was very small. → The room was [tiny].'], bank='ancient · enormous · exhausted · delighted · fantastic · tiny', long=True, stage='Practice'),
    wordsearch('Description word search', 'Find the words in the grid.', ['ancient', 'enormous', 'exhausted', 'delighted', 'tiny', 'fascinating', 'furious', 'terrified'], size=13),
    cross('Definitions crossword', 'Complete the crossword.', [('DEFINITION', 0, 0, 'A'), ('DESCRIBE', 0, 0, 'D'), ('FAMOUS', 0, 2, 'D'), ('NEARBY', 0, 4, 'D'), ('TOOL', 0, 6, 'D'), ('OBJECT', 0, 8, 'D')],
          {'DEFINITION': 'The meaning of a word, explained.', 'DESCRIBE': 'To say what someone or something is like.', 'FAMOUS': 'Known by a lot of people.', 'NEARBY': 'Not far away.', 'TOOL': 'A device you use to do a job.', 'OBJECT': 'A thing you can see or touch.'}, stage='Challenge'),
    circle('Odd one out', None, [
        '{enormous|huge|gigantic|tiny*}', '{exhausted|delighted|furious|terrified*}'.replace('terrified*','ancient*'), '{ancient|old|historic|modern*}', '{who|which|where|because*}', '{chef|pilot|nurse|hospital*}'], sep=' — '),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('It is a place where I go there every day.', 'It is a place where I go every day.'), ('The castle is very very old.', 'The castle is ancient.'), ('A thermometer is for measure the temperature.', 'A thermometer is for measuring the temperature.'),
        ('A pilot is a person who he flies planes.', 'A pilot is a person who flies planes.'), ('The film was very interesting and very good.', 'The film was fascinating.'), ('It is a thing for to open the door.', 'It is something that opens the door.')],
            tip=TRAPS + 'Replace <i>very + adjective</i> with a stronger adjective (<i>very tired</i> → <i>exhausted</i>). Never add a second subject (<i>who he</i>).'),
    write('Write a definition', 'Write a definition (using a relative clause) for a word of your choice, without saying the word. Then write 2 more.', 3,
          "It is a place where you can borrow books and study quietly. It is a tool that measures how hot something is. It is a person who looks after sick people.", 8),
], cando=['I can define people, things and places.', 'I can use precise adjectives.', 'I can describe objects without naming them.'])

# ------------------------------------------------------------------ 6.4
RT = reading("The Old Town Library is a place (1) ___ many local people go to relax and read. It was built (2) ___ 1890 and is one (3) ___ the oldest buildings in the city. There aren't (4) ___ libraries like it left today. Inside, there (5) ___ thousands of books, and visitors can borrow up (6) ___ five books at a time.",
             "The librarian, (7) ___ has worked there for over twenty years, knows almost every book on the shelves. Members must return books (8) ___ two weeks, or they have (9) ___ pay a small fine. Despite being small, the library is known (10) ___ its excellent collection of rare books.", head='The Old Town Library')
sheet(P + '04-reading-open-cloze', *MOD, 'Reading', 'Open Cloze — The Old Town Library', 4,
      'This sheet practises the <strong>open cloze</strong>: write ONE word for each gap. There are no options — think about <strong>grammar</strong> and <strong>meaning</strong>. Read the whole text first.', [
    fill('Open cloze: gaps 1–5', 'Write ONE word for each gap.', [
        '(1) The library is a place [where] many local people go to relax and read.', '(2) It was built [in] 1890.', '(3) It is one [of] the oldest buildings in the city.', "(4) There aren't [many] libraries like it left today.", '(5) Inside, there [are] thousands of books.'], long=True, stage='Warm-up'),
    fill('Open cloze: gaps 6–10', 'Write ONE word for each gap.', [
        '(6) Visitors can borrow up [to] five books at a time.', '(7) The librarian, [who] has worked there for twenty years, knows every book.', '(8) Members must return books [within] / [in] two weeks.', '(9) Or they have [to] pay a small fine.', '(10) The library is known [for] its excellent collection of rare books.'],
         long=True),
    mcq('Comprehension', 'Circle A, B or C.', [
        ('How long has the librarian worked there?', ['Two years', 'Over twenty years', 'Since 1890'], 1), ("What happens if you don't return a book in time?", ['You lose your membership', 'You have to pay a small fine', 'Nothing'], 1),
        ('What is the library especially known for?', ['Its size', 'Its excellent collection of rare books', 'Its café'], 1)], cols=1, stage='Practice'),
    match('Types of missing word', 'Draw a line from each gap type to an example from the text.', [
        ('relative pronoun', 'where / who'), ('preposition', 'in / of / to / for'), ('quantifier', 'many'), ('verb to be', 'are'), ('infinitive marker', 'to (pay)')]),
    rewrite('Why that word?', 'Explain in your own words why this word is correct. Choose from: <i>fixed phrase, grammar rule, meaning</i>.', [
        ('Gap 3: one ___ the oldest', 'fixed phrase: one of the…'), ('Gap 6: borrow up ___ five books', 'fixed phrase: up to'), ('Gap 10: known ___ its collection', 'fixed phrase: known for'), ('Gap 7: the librarian, ___ has worked there', 'grammar rule: who = person, subject')], arrow=' → '),
    circle('Practise: choose', 'Which word fits? Choose the best one.', [
        'The town {where*|which} I was born is small.', 'She is good {at*|in} languages.', 'There {is|are*} many books on the shelf.', 'I\'m looking forward {to*|for} seeing you.', 'He has lived here {since*|for} 2010.', 'I\'m interested {in*|on} history.'], stage='Challenge'),
    cloze('Your own open cloze', 'Complete this text with ONE word for each gap.', [
        'My school is a place [where] I feel comfortable. It was built [in] 1950, and it is one [of] the biggest in the city. There [are] over a thousand students, and most of them walk [to] school. The headteacher, [who] arrived last year, wants to improve it [with] new computers.']),
    write('Write your own', 'Write 3 sentences about a place in your town. Use <i>where, who</i> and <i>is known for</i>.', 3,
          "The market is a place where people buy fresh fruit every morning. The seller who works there is known for his jokes. It was built in 1900 and is one of the oldest buildings in town.", 8),
], cando=['I can fill gaps with one word in a text.', 'I can use grammar and meaning to find the missing word.', 'I can recognise fixed phrases.'], pre=RT)

# ------------------------------------------------------------------ 6.5
MODEL = '<div class="reading-text"><p>My grandfather is a person <u>who has taught me more than anyone else</u>. He\'s someone <u>whose patience seems endless</u>, and he\'s always got enough time for a good story. The house <u>where he lives</u> is full of old photographs, each of <u>which tells a small piece of our family\'s history</u>.</p></div>'
sheet(P + '05-writing-define-describe', *MOD, 'Writing', 'Define &amp; Describe an Object or Person', 5,
      'Today you write a description of a person or object that is important to you (about 90 words). Use <strong>relative clauses</strong> and <strong>precise adjectives</strong>. Study the model: the relative clauses are underlined.', [
    rewrite('Find the clauses', 'Copy the relative clauses from the model.', [
        ('Clause 1:', 'who has taught me more than anyone else'), ('Clause 2:', 'whose patience seems endless'), ('Clause 3:', 'where he lives'), ('Clause 4:', "which tells a small piece of our family's history")], arrow=' ', stage='Warm-up'),
    fill('Complete the description', 'Complete with <i>who, which, where, whose</i>.', [
        'My teacher is a person [who] always makes me laugh.', 'The café [where] we first met is now closed.', 'I have a friend [whose] house is full of animals.', 'This is the book [which] changed my life.', 'He is the neighbour [who] helped me move.', 'The village [where] my family comes from is tiny.'], long=True),
    match('Vague → precise', 'Draw a line from each vague word to a more precise adjective.', [
        ('nice', 'charming'), ('big', 'enormous'), ('old', 'ancient'), ('good', 'excellent'), ('tired', 'exhausted'), ('happy', 'delighted')], stage='Practice'),
    rewrite('Upgrade the sentence', 'Rewrite each sentence with a relative clause and a precise adjective.', [
        ('I have a nice friend. She helps me.', 'I have a charming friend who always helps me.'), ('I like the big park. We play there.', 'I like the enormous park where we play.'), ('This is an old watch. My grandfather gave it to me.', 'This is an ancient watch which my grandfather gave me.')], arrow=' →<br>'),
    cloze('Complete the model', 'Complete the description with words from the box.', [
        'My favourite object is an old wooden clock [which] belonged to my great-grandmother. It\'s the only item in my house [whose] history I know completely. The clock sits in the room [where] our family gathers every Sunday. It reminds me of a woman [who] I never met.'], bank='which · whose · where · who', stage='Challenge'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('It is a person who she is very kind.', 'It is a person who is very kind.'), ('The house where I live there is old.', 'The house where I live is old.'), ('My grandfather, that is 80, lives with us.', 'My grandfather, who is 80, lives with us.'), ('It is a thing that I love it.', 'It is something that I love.'),
        ('A friend that his house is big.', 'A friend whose house is big.'), ('He is a very very nice man.', 'He is a charming man.')]),
    grid('Plan your description', 'Complete your plan (words or short phrases).', ['Point', 'Your ideas'], [
        ['Who or what will you describe?', ''], ['One defining detail (who / which / where / whose)', ''], ['Two precise adjectives', ''], ['A story, memory or example', ''], ['Why is it important?', '']], 'Personal answers.', 5),
    write('Write your description', 'Write about 90 words defining and describing an object or a person that is important to you. Use at least two relative clauses and precise adjectives.', 9,
          "My favourite object is an old wooden clock that belonged to my great-grandmother. It's the only item in my house whose history I know completely — she brought it with her when she moved to this country. The clock, which no longer keeps perfect time, sits in the room where our family gathers every Sunday. It reminds me of a woman I never met, but whose story shaped my whole family.", 12),
], cando=['I can write a description with relative clauses.', 'I can use precise adjectives.', 'I can write about 90 words.'],
      checklist=['I used at least two relative clauses.', 'I used precise adjectives (not only <i>nice, big</i>).', 'I explained why the person or object is important.', 'I wrote about 90 words.', 'I checked spelling and punctuation (commas).'], pre=MODEL)

# ------------------------------------------------------------------ 6.6
sheet(P + '06-review-module-6', *MOD, 'General Review', 'Module 6 Review — Defining the World', 6,
      'This is the review of Module 6. It uses only lessons 6.1–6.5: relative clauses, quantifiers, <i>too / enough</i> and precise vocabulary.', [
    cloze('Grammar cloze', 'Complete with a relative pronoun, a quantifier or <i>too / enough</i>.', [
        'This is the park [where] I go running every morning. It\'s a place [that] has a lot of history — it was built by a man [whose] name I don\'t remember. There aren\'t [many] parks like it in the city; most are [too] small to have proper running paths. This one is big [enough] for everyone to enjoy.'], stage='Grammar'),
    circle('Circle the correct form', None, [
        'The woman {who*|which} helped me was kind.', 'I have {few|little*} time today.', 'It is {enough big|big enough*}.', 'The film {that I saw it|I saw*} was great.', 'There are too {much|many*} cars.', 'He is the boy {whose*|who} bike was stolen.']),
    match('Vocabulary: precise descriptions', 'Draw a line from each word to its meaning.', [
        ('enormous', 'Very big.'), ('ancient', 'Very old.'), ('exhausted', 'Very tired.'), ('delighted', 'Very happy.'), ('thermometer', 'Measures temperature.'), ('compass', 'Shows you the north.')], stage='Vocabulary'),
    mcq('Mini-reading', 'Read the text. Circle A, B or C.', [
        ('Who planted the garden?', ['The writer', 'The grandmother', 'A gardener'], 1), ('Is there enough space for a pool?', ['Yes', 'No', "Doesn't say"], 1), ('When is there plenty of room for everyone?', ['At Christmas', 'In summer', 'Never'], 0)], cols=1, stage='Reading and writing',
        pre=reading("The house on the hill is a place where three generations of my family have lived. The garden, which my grandmother planted herself, is full of ancient trees. There isn't enough space for a pool, but there's more than enough room for everyone at Christmas.", head='The house on the hill')),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('The man who he lives here is my uncle.', 'The man who lives here is my uncle.'), ('The book that I read it was good.', 'The book that I read was good.'), ('This exercise is enough easy.', 'This exercise is easy enough.'), ('There are too much people.', 'There are too many people.'),
        ('I have few money.', 'I have little money.'), ('The boy that his bike was stolen is my cousin.', 'The boy whose bike was stolen is my cousin.')]),
    order('Order the words', None, [
        ('who / She / the / woman / is / helped / me', 'She is the woman who helped me.'), ('big / The / is / enough / flat', 'The flat is big enough.'), ('where / the / is / This / café / met / we', 'This is the café where we met.'),
        ('too / is / This / for / coffee / hot / me', 'This coffee is too hot for me.'), ('time / I / have / little / much / not / too', 'I have very little time.')]),
    write('A place', 'Write 3–4 sentences defining a place that is important to you, using a relative clause.', 5,
          "My favourite place is the beach where my family used to spend every summer. It's a place whose calm atmosphere always helps me relax, especially after a stressful week.", 8),
], cando=['I can use relative clauses, quantifiers and <i>too / enough</i>.', 'I can use precise vocabulary.', 'I can define and describe places and people.'])
