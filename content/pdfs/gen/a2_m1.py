import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../../scripts'))
from ws import *

I = "The exercises get harder step by step. Do them <strong>without</strong> looking at the lesson, then check the answer key and write your score in each box."
MOD = ('A2', 1, 'Talking About the Past')
P = 'a2/m1/'
TRAPS = '<strong>Watch out!</strong> '

# ------------------------------------------------------------------ 1.1
sheet(P + '01-grammar-past-simple', *MOD, 'Grammar', 'Past Simple — Regular &amp; Irregular Verbs', 1, I, [
    fill('-ed spelling', 'Write the past simple of each regular verb.', [
        'walk → [walked]', 'stop → [stopped]', 'study → [studied]', 'live → [lived]', 'plan → [planned]', 'arrive → [arrived]', 'carry → [carried]', 'play → [played]',
        'travel → [travelled|traveled]', 'use → [used]'], cols=2, stage='Warm-up',
         tip='<strong>Spelling:</strong> +<i>d</i> after <i>-e</i> (<i>lived</i>); consonant + <i>y</i> → <i>-ied</i> (<i>studied</i>) but vowel + <i>y</i> → <i>-yed</i> (<i>played</i>); short verbs double the consonant (<i>stopped</i>).'),
    sort('Pronunciation of -ed', 'Write each verb in the column of its final sound: /t/, /d/ or /ɪd/.', None, {
        '/t/ (worked)': ['worked', 'watched', 'stopped'], '/d/ (played)': ['played', 'cleaned', 'lived'], '/ɪd/ (wanted)': ['wanted', 'needed', 'started']}),
    match('Irregular verbs', 'Draw a line from each verb to its past simple.', [
        ('go', 'went'), ('see', 'saw'), ('have', 'had'), ('write', 'wrote'), ('take', 'took'), ('buy', 'bought'), ('think', 'thought'), ('come', 'came')], stage='Practice'),
    wordsearch('Irregular past forms', 'Find the past simple forms of these verbs: <i>go, see, have, write, take, buy, think, come</i>.', ['went', 'saw', 'had', 'wrote', 'took', 'bought', 'thought', 'came'], size=11),
    cloze('Summer story', 'Complete the story with the past simple of the verb in brackets.', [
        'Last summer, I [travelled|traveled] (travel) to Portugal with my best friend. We [arrived] (arrive) in Lisbon on a Monday and we [stayed] (stay) in a small hotel near the sea. We [didn\'t have] (not / have) a car, so we [walked] (walk) everywhere. One day we [saw] (see) an amazing street party and we [danced] (dance) until midnight. I [bought] (buy) a lot of presents and I [took] (take) hundreds of photos.']),
    circle('Choose the correct form', None, [
        'I {go|went*} to Madrid last year.', 'She {buyed|bought*} a new bag.', 'They {watched*|watch} TV all evening.', 'He {wrote*|writed} me a long email.', 'We {have|had*} a great time.',
        'My parents {comed|came*} home late.', 'I {thinked|thought*} it was a good idea.', 'She {studied*|studyed} English in London.'], stage='Challenge'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('I goed to the cinema.', 'I went to the cinema.'), ('She comed late.', 'She came late.'), ("We didn't went to school.", "We didn't go to school."), ('Did you saw the film?', 'Did you see the film?'),
        ('He studyed all night.', 'He studied all night.'), ('I have seen him yesterday.', 'I saw him yesterday.'), ('Yesterday I am at home.', 'Yesterday I was at home.')],
            tip=TRAPS + 'English uses the <strong>past simple</strong> (not <i>have seen</i>) with finished times like <i>yesterday</i>. After <i>did / didn\'t</i> the verb goes back to the base form.'),
    write('Last summer', 'Write 5 sentences about what you did last summer. Use the past simple (regular and irregular verbs).', 5,
          'Last summer I went to the beach with my family. We stayed in a small apartment near the sea. Every morning I swam and every afternoon I read a book. One night we had dinner in a nice restaurant. I took a lot of photos.', 8),
], cando=['I can form the past simple of regular verbs (spelling and pronunciation).', 'I know the most common irregular past forms.', 'I can tell a short story about the past.'])

# ------------------------------------------------------------------ 1.2
sheet(P + '02-grammar-past-questions', *MOD, 'Grammar', 'Questions &amp; Negatives with did, ago/last/yesterday', 2, I, [
    order('Make questions', None, [
        ('did / go / you / Where / ?', 'Where did you go?'), ('she / Did / dinner / cook / ?', 'Did she cook dinner?'), ('they / What / did / do / ?', 'What did they do?'),
        ('you / Did / the / see / film / ?', 'Did you see the film?'), ('he / did / When / arrive / ?', 'When did he arrive?')], stage='Warm-up'),
    rewrite('Make negatives', 'Rewrite each sentence in the negative.', [
        ('I finished my homework.', "I didn't finish my homework."), ('She went to work on Sunday.', "She didn't go to work on Sunday."), ('We saw the film.', "We didn't see the film."),
        ('They bought a car.', "They didn't buy a car."), ('He called me last night.', "He didn't call me last night."), ('I was tired.', "I wasn't tired.")]),
    rewrite('Question for the answer', 'Write a question with <i>did</i> for each answer.', [
        ('I went to the cinema last night. (Where / What…)', 'Where did you go last night? / What did you do last night?'), ('She called her mother yesterday.', 'Did she call her mother yesterday? / Who did she call yesterday?'),
        ('They left because it started raining. (Why…)', 'Why did they leave?'), ('I bought a blue jacket. (What…)', 'What did you buy?'), ('We arrived at six. (What time…)', 'What time did you arrive?')], arrow=' →<br>'),
    fill('ago, last or yesterday?', 'Complete with <i>ago</i>, <i>last</i> or <i>yesterday</i>.', [
        'I finished school two years [ago].', 'We went to the beach [last] summer.', 'I saw my friend [yesterday] afternoon.', 'They moved here a month [ago].', 'She called me [last] night.',
        'I was born thirty years [ago].', 'We had a test [yesterday] morning.', 'He visited Rome [last] year.'], cols=2, stage='Practice',
         tip='<strong>ago</strong> goes AFTER the time (<i>two years ago</i>); <strong>last</strong> goes BEFORE (<i>last year</i>); <i>yesterday morning / last night</i>.'),
    match('Question and answer', 'Draw a line from each question to its best answer.', [
        ('Did you enjoy the party?', 'Yes, I did. It was great.'), ('Where did you go on holiday?', 'To Greece.'), ('When did she arrive?', 'About an hour ago.'),
        ('Why did they leave early?', 'Because they were tired.'), ('Who did you see?', 'My old teacher.')]),
    dialog('A holiday interview', 'Complete the interview with <i>did / didn\'t</i> or the past simple.', [
        ('A', 'Where [did] you go last summer?'), ('B', 'I [went] to Italy with my family.'), ('A', '[Did] you visit Rome?'), ('B', 'Yes, I [did]. And we also [saw] Venice.'),
        ('A', 'How long [did] you stay there?'), ('B', 'We [stayed] two weeks. We [didn\'t] have much money, but we had a wonderful time!')], stage='Challenge'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('Did you went to the party?', 'Did you go to the party?'), ('Where did you went?', 'Where did you go?'), ("She didn't called me.", "She didn't call me."), ('I saw him before two days.', 'I saw him two days ago.'),
        ('We went to Paris the last year.', 'We went to Paris last year.'), ('Yesterday night I slept badly.', 'Last night I slept badly.')],
            tip=TRAPS + 'In questions and negatives, <i>did</i> carries the past: the main verb stays in the <strong>base form</strong> (<i>Did you go?</i>, not <i>Did you went?</i>).'),
    write('Interview a classmate', 'Write 4 questions about last weekend using <i>did</i> and write your own answers to them.', 6,
          'Where did you go on Saturday? — I went to the park. Did you meet your friends? — Yes, I did. What did you eat for lunch? — I ate pasta. Did you watch TV in the evening? — No, I didn\'t.', 8),
], cando=['I can make past simple questions with <i>did</i>.', 'I can make negatives with <i>didn\'t</i>.', 'I can use <i>ago, last</i> and <i>yesterday</i> correctly.'])

# ------------------------------------------------------------------ 1.3
sheet(P + '03-vocabulary-life-stages', *MOD, 'Vocabulary', 'Life Stages, Dates &amp; Years', 3, I, [
    raw('Order the life stages', 'Number these life events in a logical order, 1 to 8. The first one is done.',
        '<ol class="items" style="list-style:none;padding-left:0"><li>( &nbsp; ) get married</li><li>( 1 ) be born</li><li>( &nbsp; ) retire</li><li>( &nbsp; ) graduate from university</li><li>( &nbsp; ) start primary school</li><li>( &nbsp; ) get a job</li><li>( &nbsp; ) have children</li><li>( &nbsp; ) start secondary school</li></ol>',
        'From top to bottom: 6, 1, 8, 4, 2, 5, 7, 3. (be born → start primary school → start secondary school → graduate → get a job → get married → have children → retire). Accept small variations in 5–7.', 7, stage='Warm-up'),
    match('Verb and meaning', 'Draw a line from each verb to its meaning.', [
        ('grow up', 'To become an adult.'), ('move house', 'To go and live in a different home.'), ('pass away', 'To die (a polite way).'), ('settle down', 'To start a stable life, often with a family.'),
        ('graduate', 'To finish university.'), ('retire', 'To stop working, usually when older.')]),
    fill('Years in words', 'Write these years in words (the way we say them).', [
        '1998 → [nineteen ninety-eight]', '2005 → [two thousand and five|twenty oh five|two thousand five]', '1875 → [eighteen seventy-five]', '2020 → [twenty twenty|two thousand and twenty]',
        '1990 → [nineteen ninety]', '2012 → [twenty twelve|two thousand and twelve]'], long=True, stage='Practice', tip='<strong>Years:</strong> two pairs of numbers (<i>1998 → nineteen ninety-eight</i>); from 2000: <i>two thousand and five</i> or <i>twenty twelve</i>. With a year use <i>in</i>: <i>in 1998</i>.'),
    cloze('Timeline', 'Complete the timeline with life-stage verbs from the box.', [
        'My grandmother [was born] in 1945 in a small village. She [grew up] with her six brothers and sisters. In 1963, she [got married] to my grandfather, and a few years later they [moved] to the city. She [retired] from teaching in 2005, after 40 years in the same school.'],
          bank='retired · got married · grew up · was born · moved'),
    sort('Which stage of life?', 'Write each event in the column where it usually happens.', None, {
        'Childhood': ['be born', 'start school'], 'Young adult': ['graduate', 'get a job'], 'Adult life': ['get married', 'have children'], 'Later life': ['retire', 'pass away']}),
    cross('Life crossword', 'Complete the crossword.', [('MARRIED', 3, 0, 'A'), ('MOVE', 3, 0, 'D'), ('RETIRE', 3, 2, 'D'), ('GRADUATE', 0, 6, 'D')],
          {'MARRIED': 'She got ___ in 1990 (to a husband).', 'MOVE': 'To go and live in a different house.', 'RETIRE': 'To stop working when you are old.', 'GRADUATE': 'To finish university.'}, stage='Challenge'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('I born in 1990.', 'I was born in 1990.'), ('She is dead in 2010.', 'She died in 2010.'), ('She married with Tom in 2015.', 'She married Tom in 2015.'), ('I finished the university in 2015.', 'I finished university in 2015.'),
        ('I was born the 5th of May.', 'I was born on the 5th of May.'), ('He has 70 years.', 'He is 70.')],
            tip=TRAPS + '<i>be born</i> needs <i>was / were</i>; <i>marry</i> takes no preposition; no article in <i>go to / finish university</i>; years: <i>in 1990</i>, dates: <i>on 5 May</i>.'),
    write('Your timeline', 'Write 5 sentences about the important events in your life (or the life of a family member): when and where you were born, school, moves…', 5,
          'I was born in 1995 in Valencia. I grew up there and I started primary school in 2001. I graduated from university in 2018. In 2019 I got a job in Madrid, so I moved house. I settled down in 2022.', 8),
], cando=['I can name the main stages of life.', 'I can say years and dates correctly.', 'I can talk about someone\'s life in the past.'])

# ------------------------------------------------------------------ 1.4
RT = reading("Elena Ruiz was born in 1978 in a small town in the south of Spain. As a child, she loved drawing and taking photos with her father's old camera. She grew up surrounded by mountains, which later became one of her favourite subjects.",
             "She studied art at university, but she didn't finish her degree — after two years, she left to travel around South America with just her camera and a backpack. During that trip, she took the photographs that later made her famous: portraits of people she met on the road.",
             "In 2003, she moved to Barcelona and opened her first exhibition. It wasn't very successful, but she didn't give up. Ten years later, her work was shown in galleries all over Europe. Today, Elena still travels constantly, and she says the best photos always happen when you're not looking for them.", head='Elena Ruiz — Photographer')
sheet(P + '04-reading-biography', *MOD, 'Reading', 'A Biography', 4,
      'Read the text <strong>once</strong>. Draw a timeline in your head: the <strong>years</strong> and the past verbs tell you the order. Then do the exercises.', [
    mcq('Choose the correct answer', 'Circle A, B or C.', [
        ('Where was Elena born?', ['In Barcelona', 'In the south of Spain', 'In South America'], 1), ('What did Elena do at university?', ['She finished her art degree', "She didn't finish her degree", 'She studied photography'], 1),
        ('What did she take photos of in South America?', ['Mountains', 'Buildings', 'People she met'], 2), ('What happened at her first exhibition?', ['It was very successful', "It wasn't very successful", 'Nobody came'], 1),
        ('What does Elena believe about photography?', ['You need expensive cameras', 'The best photos happen unexpectedly', 'You should always plan your photos'], 1)], cols=1, stage='Understanding'),
    raw('Order the events', 'Number these events in the order they happened, 1 to 5.',
        '<ol class="items" style="list-style:none;padding-left:0"><li>( &nbsp; ) She opened her first exhibition in Barcelona.</li><li>( &nbsp; ) She was born in the south of Spain.</li><li>( &nbsp; ) Her work was shown in galleries across Europe.</li><li>( &nbsp; ) She travelled around South America.</li><li>( &nbsp; ) She started studying art at university.</li></ol>',
        'From top to bottom: 4, 1, 5, 3, 2.', 5),
    tf('True or False?', None, [
        ('Elena loved photography as a child.', True, None), ('She finished her university degree.', False, 'she left after two years'), ('She travelled alone with a camera and a backpack.', True, None),
        ('She moved to Barcelona in 2013.', False, '2003'), ('Her first exhibition was a big success.', False, 'it wasn\'t very successful'), ('She stopped travelling.', False, 'she still travels constantly')], cols=1),
    rewrite('Vocabulary in context', 'Find a word or phrase <em>in the text</em> with the same meaning.', [
        ('Stopped trying (the opposite of <i>give up</i>) →', "didn't give up (= continued)"), ('A place where art is shown to the public →', 'exhibition / galleries'),
        ('All the time, without stopping →', 'constantly'), ('Became an adult in a place →', 'grew up')], arrow=' ', stage='Using the language'),
    grid('Elena\'s timeline', 'Complete the timeline with the year or the event.', ['Year', 'Event'], [
        ['1978', ''], ['', 'She studied art at university for two years.'], ['', 'She travelled around South America.'], ['2003', ''], ['2013', ''], ['Today', '']],
         ['1978: She was born (in the south of Spain).', 'After starting university (around 1996–98): She studied art for two years.', 'After leaving university: She travelled around South America.', '2003: She moved to Barcelona and opened her first exhibition.',
          '2013: Her work was shown in galleries all over Europe.', 'Today: She still travels constantly.'], 8),
    rewrite('Answer the questions', 'Write full sentences.', [
        ('What did Elena love as a child?', 'She loved drawing and taking photos.'), ('Why did she leave university?', 'She left to travel around South America.'),
        ('What did she take with her?', 'She took her camera and a backpack.'), ('When did she move to Barcelona?', 'She moved there in 2003.'), ('What does she say about the best photos?', "She says they always happen when you're not looking for them.")]),
    cloze('Summary', 'Complete the summary with words from the box.', [
        'Elena Ruiz [was born] in 1978. At university she [studied] art, but she [didn\'t finish] her degree. She [travelled] around South America and [took] photographs of people. In 2003 she [moved] to Barcelona. Ten years [later] her work was shown in Europe.'],
          bank='was born · studied · didn\'t finish · travelled · took · moved · later'),
    write('A life you admire', 'Write 5 sentences about the life of a person you admire (or a family member): where and when he / she was born, what he / she did, and what he / she does now.', 5,
          'My grandfather was born in 1940 in a small village. He grew up on a farm and he left school at fourteen. In 1965 he moved to the city and he got a job in a factory. He married my grandmother in 1968. Today he is retired and he loves gardening.', 8),
], cando=['I can follow the order of events in a biography.', 'I can find years, places and facts in a text.', 'I can write a short biography using the past simple.'], pre=RT)

# ------------------------------------------------------------------ 1.5
sheet(P + '05-writing-mini-biography', *MOD, 'Writing', 'My Last Weekend / A Mini-Biography', 5,
      'Today you write about the past: choose <strong>your last weekend</strong> or <strong>a mini-biography</strong>. First practise the connectors and past forms, then plan and write.', [
    fill('Time connectors', 'Complete with <i>First, Then, After that, Later</i> or <i>Finally</i>.', [
        '[First], I woke up late and had a big breakfast.', '[Then], I went for a walk in the park.', '[After that], I met some friends for lunch.', '[Later] that afternoon, we watched a film together.',
        '[Finally], I went home and relaxed all evening.'], bank='First · Then · After that · Later · Finally', stage='Warm-up'),
    raw('Order the paragraph', 'Number the sentences 1–6 to make a logical text about a weekend. The first one is done.',
        '<ol class="items" style="list-style:none;padding-left:0"><li>( &nbsp; ) After that, we had lunch in a small restaurant.</li><li>( &nbsp; ) Finally, we took the train home.</li><li>( 1 ) Last weekend I visited my cousin in Seville.</li><li>( &nbsp; ) In the afternoon, we walked along the river.</li><li>( &nbsp; ) On Saturday morning, we went to the market.</li><li>( &nbsp; ) We were tired but very happy.</li></ol>',
        'From top to bottom: 3, 5, 1, 4, 2, 6. (Correct order: Last weekend I visited… → On Saturday morning… → After that, we had lunch… → In the afternoon… → Finally, we took the train home. → We were tired but very happy.)', 5),
    circle('Past forms', 'Circle the correct past form.', [
        'On Saturday I {goed|went*} to the market.', 'We {had*|haved} lunch at two.', 'She {cooked*|cook} a big dinner.', 'Yesterday I {meet|met*} my old teacher.', 'They {wanted*|wanteded} to go to the cinema.', 'He {didn\'t go*|didn\'t went} to work.'], stage='Practice'),
    rewrite('Join the ideas', 'Join the two sentences with the word in brackets.', [
        ('I woke up late. I had a big breakfast. (and)', 'I woke up late and had a big breakfast.'), ('We wanted to go to the beach. It rained. (but)', 'We wanted to go to the beach but it rained.'),
        ('We stayed at home. It was cold. (because)', 'We stayed at home because it was cold.'), ('I finished work. I went home. (then)', 'I finished work. Then I went home.'), ('She was tired. She went to bed early. (so)', 'She was tired so she went to bed early.')]),
    cloze('Complete the text', 'Complete the weekend text with the past simple of the verbs in the box.', [
        'Last weekend I [visited] my grandparents. On Saturday we [went] to the market and we [bought] fresh fruit. In the afternoon my grandfather [told] us funny stories. On Sunday I [helped] my grandmother in the kitchen, and we [ate] a big paella.'],
          bank='visited · went · bought · told · helped · ate'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('Last weekend I have visited my grandmother.', 'Last weekend I visited my grandmother.'), ('First, I go to the market and then I bought fruit.', 'First, I went to the market and then I bought fruit.'),
        ('I was born in 1990 and I live in Madrid when I was a child.', 'I was born in 1990 and I lived in Madrid when I was a child.'), ('We eated paella.', 'We ate paella.'), ('Then we are going home.', 'Then we went home.'), ('In Saturday we went out.', 'On Saturday we went out.')],
            stage='Challenge', tip=TRAPS + 'A story about a finished time uses the <strong>past simple</strong> from beginning to end. Don\'t mix present and past, and don\'t use <i>have + participle</i>.'),
    grid('Plan your text', 'Choose ONE option and complete the notes.', ['Option A: My last weekend', 'Option B: A mini-biography'], [
        ['3–4 activities, in order:', 'Person, and where / when born:'], ['', '2 important events in the life:'], ['', ''], ['A feeling at the end:', 'What he / she is doing now:']],
         'Personal answers.', 6),
    write('Write your text', 'Write 50–60 words about your last weekend OR a short biography of someone you admire. Use the past simple and at least two time connectors.', 7,
          'Last weekend I visited my cousin in Seville. On Saturday morning we went to the market and we bought some fruit. After that, we had lunch in a small restaurant. In the afternoon we walked along the river and I took a lot of photos. Finally, we took the train home. I was tired but very happy.', 10),
], cando=['I can organise a story in order with time connectors.', 'I can use the past simple consistently.', 'I can write 50–60 words about the past.'],
      checklist=['I used the past simple from beginning to end.', 'I used at least two time connectors (<i>First, Then, After that, Later, Finally</i>).', 'I used irregular verbs correctly (<i>went, had, saw</i>…).', 'I included dates / times (<i>on Saturday, in 2003</i>).', 'I wrote 50–60 words and checked spelling.'])

# ------------------------------------------------------------------ 1.6
sheet(P + '06-review-module-1', *MOD, 'General Review', 'Module 1 Review — Talking About the Past', 6,
      'This is the review of Module 1. It uses only lessons 1.1–1.5: past simple (regular and irregular), questions and negatives with <i>did</i>, <i>ago / last / yesterday</i>, life stages and years.', [
    cloze('Grammar cloze', 'Complete with the past simple (positive, negative or question) and <i>ago / last / yesterday</i>.', [
        'My uncle [was born] (be born) in Ireland, but he [didn\'t grow up] (not / grow up) there — his family [moved] (move) to Canada when he was two. He [studied] (study) medicine at university and [graduated] (graduate) in 1995. [Did] he [get married] (get married) young? No, he [settled down] (settle down) only five years [ago].'], stage='Grammar'),
    circle('Circle the correct word', None, [
        'We {go|went*} to the beach last summer.', 'Did you {saw|see*} the film?', 'She {didn\'t phone*|didn\'t phoned} me.', 'I started school three years {ago*|last}.', 'We met {yesterday*|ago} morning.', 'He {was*|were} born in 1980.']),
    match('Vocabulary: life stages', 'Draw a line from each verb to its meaning.', [
        ('retire', 'To stop working, usually when older.'), ('pass away', 'To die.'), ('move house', 'To go and live somewhere else.'), ('graduate', 'To finish university.'),
        ('grow up', 'To become an adult.'), ('get a job', 'To start working for a company.')], stage='Vocabulary'),
    fill('Years and dates', 'Write the years in words.', [
        '1995 → [nineteen ninety-five]', '2008 → [two thousand and eight|two thousand eight|twenty oh eight]', '1850 → [eighteen fifty]', '2019 → [twenty nineteen|two thousand and nineteen]'], long=True),
    mcq('Mini-reading', 'Read the text. Circle A, B or C.', [
        ('Where did Marco grow up?', ['In a city', 'In a small village', 'In Rome'], 1), ('Where did he learn to cook?', ['At university', 'In a cooking school', "In his family's restaurant"], 2),
        ('When did he open his own restaurant?', ['Last year', 'Ten years ago', 'In 1990'], 1), ('What happened last year?', ['His restaurant won an award', 'He left Italy', 'He opened a restaurant'], 0)], cols=1, stage='Reading and writing',
        pre=reading("Marco was born in Italy in 1990. He grew up in a small village near Rome. He didn't study at university — instead, he learned to cook in his family's restaurant. Ten years ago, he opened his own restaurant in the city, and last year it won a national award.", head="Marco's story")),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('I goed to Paris last year.', 'I went to Paris last year.'), ("She didn't went to school.", "She didn't go to school."), ('Did you saw him?', 'Did you see him?'), ('I have seen her yesterday.', 'I saw her yesterday.'),
        ('I born in 1990.', 'I was born in 1990.'), ('I finished school before two years.', 'I finished school two years ago.')]),
    order('Order the words', None, [
        ('did / born / you / Where / were / ?', 'Where were you born?'), ('ago / moved / years / We / three / here', 'We moved here three years ago.'), ("didn't / He / his / finish / degree", "He didn't finish his degree."),
        ('did / you / When / graduate / ?', 'When did you graduate?'), ('last / She / retired / year', 'She retired last year.')]),
    write('An event in your past', 'Write 4–5 sentences about an important event in your past. Use the past simple and at least one time expression (<i>ago / last / yesterday / in…</i>).', 5,
          'Three years ago I moved to a new city. I left my old school and I started university. At first I didn\'t know anyone, but I made new friends quickly. Last year I got my first job in a shop.', 10),
], cando=['I can use the past simple (positive, negative, questions).', 'I can use life-stage vocabulary and say years.', 'I can read and write a short text about past events.'])
