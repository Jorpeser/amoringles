import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../../scripts'))
from ws import *

I = "The exercises get harder step by step. Do them <strong>without</strong> looking at the lesson, then check the answer key and write your score in each box."
MOD = ('B1', 7, 'Fluency &amp; Exam Texts')
P = 'b1/m7/'
TRAPS = '<strong>Watch out!</strong> '

# ------------------------------------------------------------------ 7.1
sheet(P + '01-grammar-gerunds-infinitives', *MOD, 'Grammar', 'Gerunds &amp; Infinitives', 1, I, [
    fill('-ing or to + infinitive?', 'Complete with the correct form of the verb in brackets.', [
        'I really enjoy [reading] (read) before bed.', 'She decided [to change] (change) careers last year.', 'He avoids [eating] (eat) sugar as much as possible.', 'They promised [to arrive] (arrive) on time this time.',
        'I don\'t mind [waiting] (wait) a few more minutes.', 'We hope [to visit] (visit) Japan next year.'], long=True, stage='Warm-up',
         tip='<strong>+ -ing</strong>: enjoy, avoid, finish, suggest, mind, keep, practise. <strong>+ to + infinitive</strong>: decide, want, hope, promise, plan, agree, refuse, learn. <strong>-ing as subject</strong>: <i>Swimming is good.</i>'),
    sort('Classify the verbs', 'Write each verb in the correct group.', None, {'+ -ing': ['enjoy', 'avoid', 'finish', 'suggest'], '+ to + infinitive': ['decide', 'want', 'hope', 'promise']}),
    circle('Choose the correct form', None, [
        'I want {to go*|going} home.', 'She suggested {to go|going*} to the cinema.', 'He refused {to answer*|answering} the question.', 'I enjoy {to swim|swimming*}.', "I'm looking forward to {see|seeing*} you.", 'It is important {to be*|being} on time.'], stage='Practice'),
    rewrite('Correct the mistake', 'Each sentence has one mistake. Write the correct sentence.', [
        ('She suggested to go to the cinema.', 'She suggested going to the cinema.'), ('I finished to write the report.', 'I finished writing the report.'), ('They want going home now.', 'They want to go home now.'),
        ('He avoided to answer.', 'He avoided answering.'), ('I hope seeing you soon.', 'I hope to see you soon.')], arrow=' →<br>'),
    match('Same verb, different meaning', 'Draw a line from each sentence to its meaning.', [
        ('I stopped smoking.', 'I no longer smoke.'), ('I stopped to smoke.', 'I stopped in order to have a cigarette.'), ('I remember meeting her.', 'I have a memory of that meeting.'), ('I remembered to meet her.', 'I did not forget to meet her.'),
        ('I tried to open it.', 'I made an effort but it was hard.')], stage='Challenge'),
    rewrite('Complete with your own ideas', 'Finish each sentence with a gerund or an infinitive.', [
        ('I enjoy…', 'I enjoy listening to music.'), ('I hope…', 'I hope to travel to Japan.'), ("I'm planning…", "I'm planning to learn the guitar."), ('I avoid…', 'I avoid eating junk food.'), ("I don't mind…", "I don't mind waking up early.")], arrow=' → '),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('I look forward to see you.', 'I look forward to seeing you.'), ('He is good in play tennis.', 'He is good at playing tennis.'), ('For to learn English you need practice.', 'To learn English you need practice.'), ('I want that you come.', 'I want you to come.'),
        ('Smoke is bad for your health.', 'Smoking is bad for your health.'), ('She enjoys to dance.', 'She enjoys dancing.')], tip=TRAPS + 'After a <strong>preposition</strong> always use <strong>-ing</strong> (<i>good at playing, look forward to seeing</i>). <i>want + object + to</i> (never <i>want that</i>).'),
    write('About you', 'What do you enjoy doing in your free time? What have you decided to do this year? Write 4 sentences.', 4,
          "I enjoy playing the guitar and reading. I don't mind getting up early. This year I've decided to learn Italian. I hope to travel to Italy next summer.", 8),
], cando=['I can use gerunds and infinitives after common verbs.', 'I can use -ing after prepositions.', 'I can talk about my plans and likes.'])

# ------------------------------------------------------------------ 7.2
sheet(P + '02-grammar-phrasal-verbs-connectors', *MOD, 'Grammar', 'Phrasal Verbs &amp; Connectors — Integrated Review', 2, I, [
    match('Phrasal verb and meaning', 'Draw a line from each phrasal verb to its meaning.', [
        ('look forward to', 'To feel excited about something in the future.'), ('put off', 'To delay doing something.'), ('run into', 'To meet someone by chance.'), ('find out', 'To discover information.'), ('give up', 'To stop trying.'), ('take after', 'To look or behave like a family member.')], stage='Warm-up'),
    fill('Complete with the phrasal verb', 'Use the correct form.', [
        'I\'m really [looking forward to] the holidays this year.', 'Guess who I [ran into] at the supermarket — your old teacher!', 'Stop [putting off] your homework — do it now!', 'I [found out] that the meeting was cancelled.', 'Don\'t [give up] — you\'re almost there!', 'She [takes after] her mother — they both love music.'], long=True,
         bank='looking forward to · ran into · putting off · found out · give up · takes after'),
    fill('Connectors', 'Complete with <i>although, despite, so that</i> or <i>as a result</i>.', [
        '[Although] it was raining, we went for a walk.', '[Despite] the rain, we went for a walk.', 'She studied hard [so that] she could pass the exam.', 'He didn\'t prepare for the interview. [As a result], he didn\'t get the job.',
        '[Although] she was tired, she kept working.', '[Despite] being ill, he went to work.'], long=True, stage='Practice',
         tip='<strong>although + clause</strong> · <strong>despite + noun / -ing</strong> · <strong>so that</strong> = purpose · <strong>as a result</strong> = consequence (new sentence).'),
    rewrite('Join the sentences', 'Join each pair with the connector in brackets.', [
        ('It was cold. We went swimming. (although)', 'Although it was cold, we went swimming.'), ('It was cold. We went swimming. (despite)', 'Despite the cold, we went swimming.'), ('I saved money. I could buy a car. (so that)', 'I saved money so that I could buy a car.'),
        ('He missed the bus. He was late. (as a result)', 'He missed the bus. As a result, he was late.'), ('She was nervous. She spoke well. (although)', 'Although she was nervous, she spoke well.')], arrow=' →<br>'),
    circle('Choose the correct connector', None, [
        '{Although*|Despite} it was late, we kept talking.', '{Although|Despite*} the traffic, we arrived on time.', 'I took an umbrella {so that*|despite} I would not get wet.', 'He didn\'t study. {As a result*|Although}, he failed.', '{Despite*|Although} feeling tired, she went out.'], stage='Challenge'),
    order('Order the words', None, [
        ('looking / I\'m / to / forward / seeing / you', "I'm looking forward to seeing you."), ('it / Although / raining / was / went / we / out', 'Although it was raining, we went out.'), ('Despite / ill / being / he / went / to / work', 'Despite being ill, he went to work.'),
        ('I / early / left / so / catch / that / could / I / the / train', 'I left early so that I could catch the train.'), ('found / She / out / the / truth', 'She found out the truth.')]),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('Despite it was raining, we went out.', 'Despite the rain, we went out. / Although it was raining, we went out.'), ('Although of the rain, we went out.', 'Despite the rain, we went out.'), ('I stay in for to rest.', 'I stay in to rest.'),
        ('I look forward to meet you.', 'I look forward to meeting you.'), ('I run into with my friend.', 'I ran into my friend.'), ('Although the rain, we went out.', 'Although it was raining, we went out.')], tip=TRAPS + '<i>aunque</i> → <i>although + clause</i>; <i>a pesar de</i> → <i>despite + noun / -ing</i>. <i>run into</i> takes a direct object (no <i>with</i>).'),
    write('Your week', 'Write 3 sentences about your week using <i>although, despite</i> or <i>so that</i>.', 3,
          "Although I was tired, I went to the gym on Monday. Despite the rain, we played football on Wednesday. I got up early on Friday so that I could finish my project.", 8),
], cando=['I can use common phrasal verbs.', 'I can use <i>although, despite, so that, as a result</i>.', 'I can combine ideas in complex sentences.'])

# ------------------------------------------------------------------ 7.3
sheet(P + '03-vocabulary-integrated-review', *MOD, 'Vocabulary', 'Integrated Vocabulary Review', 3, I, [
    match('Word and topic', 'Draw a line from each word to its module topic.', [
        ('renewable energy', 'Environment & tech (M2)'), ('give up', 'Habits & change (M1)'), ('claim', 'Media & reporting (M4)'), ('manufactured', 'Processes (M5)'), ('weigh up', 'Dilemmas & advice (M3)'), ('ancient', 'Precise description (M6)')], stage='Warm-up'),
    fill('Gap-fill review', 'Complete with a word from Exercise 1.', [
        'Solar power is a good example of [renewable energy].', 'The company [claims] to be the market leader.', 'These cars are [manufactured] in a huge factory.', 'That castle is absolutely [ancient] — it\'s over 800 years old.', 'You should [weigh up] the pros and cons before deciding.',
        'He decided to [give up] smoking.'], long=True, bank='renewable energy · claims · manufactured · ancient · weigh up · give up'),
    grid('Word building', 'Complete the table with the missing word forms.', ['Verb', 'Noun', 'Adjective'], [
        ['decide', 'decision', ''], ['invent', '', 'inventive'], ['succeed', '', 'successful'], ['create', 'creation', ''], ['protect', '', 'protective']],
         ['decide → decision → decisive', 'invent → invention → inventive', 'succeed → success → successful', 'create → creation → creative', 'protect → protection → protective'], 5, stage='Practice'),
    wordsearch('Review word search', 'Find the words in the grid.', ['decision', 'invention', 'climate', 'journalist', 'package', 'ancient', 'dilemma', 'habit'], size=13),
    cross('Review crossword', 'Complete the crossword.', [('DECISION', 0, 0, 'A'), ('DENY', 0, 0, 'D'), ('CLAIM', 0, 2, 'D'), ('SUCCEED', 0, 4, 'D'), ('OPTION', 0, 6, 'D')],
          {'DECISION': 'A choice you make after thinking.', 'DENY': 'To say something is not true.', 'CLAIM': 'To say something is true without proof.', 'SUCCEED': 'To achieve what you wanted.', 'OPTION': 'One of the things you can choose.'}, stage='Challenge'),
    circle('Odd one out', None, [
        '{claim|deny|admit|manufacture*}', '{ancient|enormous|exhausted|delighted*}'.replace('delighted*','recycle*'), '{headline|journalist|article|dilemma*}', '{give up|take up|carry on|climate*}', '{raw materials|packaged|delivered|journalist*}'], sep=' — '),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('I took a decision.', 'I made a decision.'), ('The contamination is a problem.', 'Pollution is a problem.'), ('He said me the truth.', 'He told me the truth.'), ('She has a doubt about it.', 'She has doubts about it.'),
        ('I assisted to the meeting.', 'I attended the meeting.'), ('It is an actual problem.', 'It is a current problem.')], tip=TRAPS + 'False friends: Spanish <i>actual</i> = <i>current</i> (not <i>actual</i>); <i>assist</i> = <i>ayudar</i> (not <i>asistir</i>); <i>contamination</i> exists but <i>pollution</i> is the usual word.'),
    write('Personal review', 'Which topic from this level did you find most useful? Why? Write 4 sentences using at least four words from this sheet.', 4,
          "I found the topic of environment and technology most useful. I had to weigh up the pros and cons of new inventions. Renewable energy is a key idea for the future. I decided to recycle more and give up plastic bags.", 8),
], cando=['I can use vocabulary from all seven modules.', 'I can form related words (noun, adjective).', 'I can talk about topics from B1.'])

# ------------------------------------------------------------------ 7.4
RT = reading("At the age of 65, Priya Sharma decided to do something most people her age wouldn't consider: she went back to university. She had worked as an accountant for over thirty years, but she had always dreamed of studying literature, something she had given up when she was young in order to support her family. \"People told me I was too old to start again,\" she says, \"but I didn't let that stop me.\"",
             "Her children were sceptical at first — they worried she wouldn't be able to keep up with the workload, or that she'd feel out of place among much younger classmates. However, Priya found that most students were friendly and curious about her experience, and several even asked her for advice about balancing work and study.",
             "The first year wasn't easy. She had to get used to writing essays again, something she hadn't done in decades, and she often stayed up late finishing assignments. Despite these challenges, she refused to give up, and by the end of the year, her grades were among the best in her class.",
             "Now, three years later, Priya has just been offered the chance to have her own poetry collection published — something she claims she never would have imagined when she was younger. \"If I could give one piece of advice,\" she says, \"it would be that it's never too late to become the person you always wanted to be.\"", head='The Woman Who Never Stopped Learning')
sheet(P + '04-reading-pet-length-text', *MOD, 'Reading', 'The Woman Who Never Stopped Learning', 4,
      'Read the longer text, as in the PET exam. Read the questions first, then underline in the text the part that gives each answer.', [
    mcq('Exam questions 1–5', 'Circle A, B, C or D.', [
        ('What had Priya done for over thirty years?', ['Studied literature', 'Worked as an accountant', 'Taught at a university', 'Written poetry'], 1), ('Why had Priya given up studying literature when she was young?', ["She wasn't interested", "She wasn't good enough", 'She needed to support her family', "Her parents didn't allow it"], 2),
        ("What did Priya's children worry about?", ["That she'd spend too much money", "That she wouldn't manage the workload or fit in", "That she'd stop working completely", "That she'd move away"], 1), ('How did the other students treat Priya?', ['They avoided her', 'They were friendly and curious', "They didn't notice her", 'They complained about her'], 1),
        ('What has Priya recently been offered?', ['A teaching job', 'A promotion', 'The chance to publish a poetry collection', 'A scholarship'], 2)], cols=1, stage='Exam questions'),
    tf('True, False or Doesn\'t say?', None, [
        ("Priya's first year at university was difficult.", True, None), ("Priya's grades were the best in her class every year.", False, "doesn't say — only that they were among the best in the first year"), ('Priya believes it is never too late to change your life.', True, None),
        ('Priya studied literature before.', False, 'she gave it up when she was young'), ('She is now a teacher.', False, "doesn't say")], stage='Practice'),
    match('Words in context', 'Draw a line from each word to its meaning.', [
        ('sceptical', 'not sure something is true or good'), ('workload', 'the amount of work you have to do'), ('assignment', 'a piece of work given by a teacher'), ('curious', 'interested in learning about something'), ('collection', 'a group of things gathered together')]),
    fill('Verb forms in the text', 'Complete with the correct form.', [
        'She [had worked] (work) as an accountant for over thirty years.', 'She [had given up] (give up) studying literature when she was young.', 'She [refused] (refuse) to give up.', 'She has just [been offered] (offer) the chance to have her poetry [published] (publish).'], long=True),
    rewrite('Reported speech', 'Report what Priya said.', [
        ('"People told me I was too old to start again."', 'Priya said that people had told her she was too old to start again.'), ('"I didn\'t let that stop me."', "Priya said that she hadn't let that stop her."), ('"It\'s never too late."', "Priya said that it was never too late.")], arrow=' →<br>', stage='Challenge'),
    rewrite('Find evidence', 'Copy the part of the text that answers each question.', [
        ('How long did she work as an accountant?', 'for over thirty years'), ('What was difficult about the first year?', 'She had to get used to writing essays again.'), ('What is her advice?', "it's never too late to become the person you always wanted to be.")], arrow=' → '),
    cloze('Summary', 'Complete the summary with words from the box.', [
        'Priya Sharma worked as an [accountant] for thirty years. At 65, she went back to [university] to study [literature]. At first her children were [sceptical], but the other students were [friendly]. Despite the difficulties, she did very [well], and now she can [publish] her poetry.'], bank='accountant · university · literature · sceptical · friendly · well · publish'),
    write('Your opinion', 'Do you think it is ever too late to learn something new? Write 4–5 sentences, using a conditional or a connector.', 5,
          "I don't think it's ever too late to learn something new. Although learning can be harder when you are older, it is also very rewarding. If I decided to go back to university at 65, I would study history. Despite the challenges, Priya shows that anything is possible.", 8),
], cando=['I can understand a longer text and answer exam questions.', 'I can distinguish true, false and doesn\'t say.', 'I can give my opinion about a text.'], pre=RT)

# ------------------------------------------------------------------ 7.5
TASK = '<div class="reading-text"><p><strong>PET Writing Part 2 — choose ONE task.</strong></p><p><strong>Option A — Article:</strong> An English-language magazine is running a series called <em>"Learning something new"</em>. Write an article about a skill you learned that changed your life.</p><p><strong>Option B — Story:</strong> Your story must begin with this sentence: <em>"As soon as I opened the door, I knew something was different."</em></p><p>Write about 100 words for your chosen task.</p></div>'
sheet(P + '05-writing-pet-article-story', *MOD, 'Writing', 'PET Writing Part 2 — Article or Story', 5,
      'In PET Writing Part 2 you choose <strong>an article or a story</strong> (about 100 words). Decide which one is easier for you and plan before you write.', [
    match('Structure', 'Draw a line from each task type to its structure.', [
        ('Article', 'Introduction, 2–3 points, conclusion with opinion'), ('Story', 'Beginning (given), events in order, an ending'), ('Both', 'Linkers and a range of tenses')], stage='Warm-up'),
    match('Useful language', 'Draw a line from each phrase to the type of text.', [
        ('In my opinion…', 'article'), ('On balance…', 'article'), ('Suddenly…', 'story'), ('As soon as…', 'story'), ('Learning this skill taught me…', 'article'), ('In the end…', 'story')]),
    circle('Choose the correct form', None, [
        'Two years ago I {decided*|have decided} to take up sign language.', 'As soon as I {opened*|have opened} the door, I knew something was different.', 'I never {imagined|had imagined*} it would change my life.', 'The house {was|were*} completely silent.'.replace('{was|were*}','{was*|were}'), 'I had {never been*|never was} so surprised.'], stage='Practice'),
    rewrite('Upgrade the sentence', 'Make each sentence better with a connector or a precise adjective.', [
        ('I learned to swim. It was good.', 'I learned to swim, and it was one of the best things I have ever done.'), ('The house was quiet.', 'The house was completely silent.'), ('I was surprised.', 'I was absolutely amazed.'),
        ('I started a course. I made friends.', 'As I started the course, I also made new friends.')], arrow=' →<br>'),
    rewrite('Plan: article', 'Complete the plan for Option A.', [
        ('Skill:', 'sign language'), ('How I learned:', 'an evening course'), ('How it changed my life:', 'new friends, new way of communicating'), ('Conclusion:', 'one of the best decisions I have ever made')], arrow=' ', stage='Challenge'),
    rewrite('Plan: story', 'Complete the plan for Option B.', [
        ('What did I notice?', 'the house was silent'), ('What happened next?', 'I called out; nobody answered'), ('The surprise / ending:', 'my family jumped out: it was my birthday')], arrow=' '),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('Two years ago I have decided to learn it.', 'Two years ago I decided to learn it.'), ('As soon as I will open the door, I knew.', 'As soon as I opened the door, I knew.'), ('I was very surprised of the party.', 'I was very surprised by the party.'),
        ('I was agree with her.', 'I agreed with her.'), ('It was a lot of fun.', 'It was great fun.'), ('At the end I was happy.', 'In the end I was happy.')]),
    write('Write your text', 'Write about 100 words for the task you chose (article or story). Use a range of tenses and linkers.', 10,
          "Two years ago, I decided to take up sign language, mostly out of curiosity. I never imagined it would change my life so much. As I got used to a new way of communicating, I also became friends with people I never would have met otherwise. Learning this skill taught me that communication is about much more than words. On balance, it's one of the best decisions I've ever made, and I'd recommend it to anyone.", 12),
], cando=['I can choose and plan an exam task.', 'I can write an article or a story.', 'I can use a range of tenses and linkers.'],
      checklist=['My text follows the structure for the task type I chose.', 'I used a range of tenses (not just one).', 'I used at least one connector or sequencer.', 'My text is about 100 words.', 'I checked spelling and punctuation.'], pre=TASK)

# ------------------------------------------------------------------ 7.6 PET checkpoint
RTK = reading("Daniel had worked as a lawyer for fifteen years when he decided to give it all up and become a carpenter. Many of his friends were sceptical at first — some even claimed he was making a huge mistake. However, Daniel had always dreamed of working with his hands, something his demanding job had never allowed.",
              "The first year wasn't easy. He'd been used to a stable salary, and building a new business from nothing was stressful. If he had known how difficult it would be, he admits, he might have hesitated. Despite the challenges, he never regretted his decision. The furniture he makes is now sold in shops across the country, and he's often asked to give interviews about his career change.",
              "\"People used to tell me I was too old to start again,\" Daniel says, \"but I've learned that it's never too late to build the life you actually want.\"", head='Changing Course')
sheet(P + '06-review-module-7-checkpoint-b1', *MOD, 'B1 Checkpoint', 'B1 Checkpoint — PET-style Review', 6,
      'This is the <strong>B1 Checkpoint</strong>, in the style of the Cambridge PET (B1 Preliminary). It covers the whole level. Do it in one go, without the lessons, then check your score: <strong>70% or more means you are ready for B2</strong>.', [
    circle('Part 1 — Multiple-choice cloze', 'Choose the correct word for each gap.', [
        '(1) I {study|have studied*|studied} English for over ten years.', '(2) I {learn|have been learning*|learned} Japanese since last year too.', '(3) If I {have|had*|will have} more free time, I would take up a third language.', '(4) My teacher, {who*|which|whose} has taught me for years, says consistency matters most.',
        '(5) She {said|told*|tell} me last week that my pronunciation had improved a lot.', '(6) She also told me {practise|to practise*|practising} a little every day.', '(7) This method {recommends|is recommended*|recommended} by most language experts.',
        "(8) My classmate is not in class, but I saw her playing tennis an hour ago — she {must|might|can\'t*} be ill.", "(9) The course {who|which*|whose} I'm studying is run by a small local school.", '(10) I really enjoy {practise|practising*|to practise} with native speakers whenever I can.'], cols=1, stage='Grammar'),
    match('Part 2 — Vocabulary', 'Draw a line from each word to its definition.', [
        ('give up', 'To stop doing something.'), ('weigh up', 'To consider the advantages and disadvantages.'), ('claim', 'To say something is true without full proof.'), ('manufactured', 'Made in a factory.'), ('ancient', 'Very old.'),
        ('look forward to', 'To feel excited about something in the future.'), ('deforestation', 'Cutting down forests on a large scale.'), ('deny', 'To say something is not true.')], stage='Vocabulary'),
    mcq('Part 3 — Reading', 'Read the text. Circle A, B or C.', [
        ("What was Daniel's job before he became a carpenter?", ['Lawyer', 'Teacher', 'Doctor'], 0), ('How did some of his friends react to his decision?', ['They were supportive immediately', 'They thought it was a mistake', "They didn't notice"], 1),
        ('What does Daniel say about the first year?', ['It was easy', 'It was stressful', "It didn't change anything"], 1), ("Where is Daniel's furniture sold now?", ['In shops across the country', 'Only locally', "It isn't sold yet"], 0)], cols=1, stage='Reading', pre=RTK),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ("If it will rain, we'll stay at home.", "If it rains, we'll stay at home."), ('She said me she was tired.', 'She told me she was tired.'), ('I live here since 2020.', "I've lived here since 2020."), ('English speaks in many countries.', 'English is spoken in many countries.'),
        ('The man who he lives here is my uncle.', 'The man who lives here is my uncle.'), ('I look forward to see you.', 'I look forward to seeing you.')], stage='Mixed review'),
    fill('Verbs in context', 'Complete with the correct form of the verb in brackets.', [
        'If I [were] (be) you, I [would take] (take) the job.', 'The telephone [was invented] (invent) by Bell in 1876.', 'He said he [had finished] (finish) his homework.', 'She suggested [going] (go) to the cinema.', 'I\'m going to [have] my hair [cut] (cut) tomorrow.',
        '[Although] it was raining, we went out.'], long=True),
    order('Order the words', None, [
        ('known / The / for / library / its / is / books', 'The library is known for its books.'), ('been / She / working / for / has / here / years', 'She has been working here for years.'), ('he / me / asked / if / I / ready / was', 'He asked me if I was ready.'),
        ('who / The / woman / helped / me / is / my / aunt', 'The woman who helped me is my aunt.'), ('would / I / If / more / time, / I / learn / Chinese', 'If I had more time, I would learn Chinese.')]),
    write('Part 4 — Guided writing', 'Write about a decision that changed someone\'s life — yours or someone you know (90–100 words). Use at least one conditional, one passive or reported-speech structure, and one relative clause.', 10,
          "My aunt, who had worked in an office for twenty years, decided to give it all up and open a small bakery. If she hadn't taken that risk, she often says, she would still feel unfulfilled. At first, people claimed the business would fail, but it has been recommended in several local magazines since then. She's never regretted her decision, and she says it's the best choice she's ever made.", 12),
], cando=['I can use the main B1 grammar: perfect tenses, conditionals, passive, reported speech, relative clauses.', 'I can understand longer texts and answer exam questions.', 'I can write an article, story, email or message of about 100 words.'])
