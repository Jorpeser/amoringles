import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../../scripts'))
from ws import *

I = "The exercises get harder step by step. Do them <strong>without</strong> looking at the lesson, then check the answer key and write your score in each box."
MOD = ('A1', 4, 'Daily Life')
P = 'a1/m4/'
TRAPS = '<strong>Watch out!</strong> '

# ------------------------------------------------------------------ 4.1
sheet(P + '01-grammar-present-simple', *MOD, 'Grammar', 'Present Simple', 1, I, [
    fill('Third person: -s / -es / -ies', 'Write the correct form after <i>he / she</i>.', [
        'go → she [goes]', 'watch → he [watches]', 'study → she [studies]', 'have → he [has]', 'do → she [does]', 'play → he [plays]',
        'wash → she [washes]', 'fly → he [flies]', 'finish → she [finishes]', 'carry → he [carries]'], cols=2, stage='Warm-up',
         tip='<strong>Rules:</strong> most verbs +<i>s</i>; verbs in <i>-s, -sh, -ch, -x, -o</i> +<i>es</i>; consonant + <i>y</i> → <i>ies</i>; <i>have → has</i>.'),
    circle('Choose the correct form', None, [
        'She {work|works*} in a hospital.', 'They {live*|lives} in Madrid.', 'My brother {watch|watches*} TV every night.', 'We {doesn\'t|don\'t*} like coffee.',
        'He {don\'t|doesn\'t*} play tennis.', '{Do*|Does} you speak English?', '{Do|Does*} she live near here?', 'My mother {studys|studies*} French.']),
    fill('Positive, negative or question?', 'Use the verb in brackets in the correct form.', [
        'She [works] (work) in a hospital.', 'They [don\'t live] (not / live) in Madrid.', '[Do] you [speak] (speak) English?', 'He [doesn\'t like] (not / like) coffee.',
        'What time [does] the shop [open] (open)?', 'My parents [watch] (watch) the news every evening.'], stage='Practice'),
    order('Order the words', None, [
        ('does / she / Where / work / ?', 'Where does she work?'), ("don't / We / on / school / have / Sundays", "We don't have school on Sundays."),
        ('breakfast / you / Do / have / ?', 'Do you have breakfast?'), ('up / early / gets / He / never', 'He never gets up early.'), ("doesn't / tea / My / like / sister", "My sister doesn't like tea.")]),
    rewrite('Ask the question', 'Write a question for each answer using <i>do / does</i>.', [
        ('Yes, I play tennis every weekend.', 'Do you play tennis every weekend?'), ("No, she doesn't work on Saturdays.", 'Does she work on Saturdays?'),
        ('They live in a small flat. (Where…)', 'Where do they live?'), ('He finishes work at six. (What time…)', 'What time does he finish work?'),
        ('Yes, my parents like football.', 'Do your parents like football?')], arrow=' → ', stage='Challenge'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('She work in a bank.', 'She works in a bank.'), ('Do she like pizza?', 'Does she like pizza?'), ("He doesn't likes coffee.", "He doesn't like coffee."), ('I no play football.', "I don't play football."),
        ('Where lives your sister?', 'Where does your sister live?'), ('Does he has a car?', 'Does he have a car?'), ('My father go to work by bus.', 'My father goes to work by bus.')],
            tip=TRAPS + 'English needs <i>do / does</i> for questions and negatives. After <i>does</i> the main verb has no <i>-s</i>: <i>Does he have…? He doesn\'t like…</i>'),
    fill('Short answers', 'Answer with a short answer (<i>Yes, I do. / No, she doesn\'t.</i>). Write ✓ = yes, ✗ = no.', [
        'Do you like pizza? (✓) — Yes, I [do].', 'Does your best friend live near you? (✗) — No, he [doesn\'t].', 'Do your parents work at weekends? (✗) — No, they [don\'t].',
        'Does your teacher speak Spanish? (✓) — Yes, she [does].', 'Do we have homework today? (✓) — Yes, we [do].', 'Does the dog sleep in your room? (✗) — No, it [doesn\'t].'], cols=1),
    write('A friend\'s habits', 'Write 5 sentences about what a friend or family member does (and doesn\'t do) every day. Use the present simple.', 5,
          'My brother works in a shop. He starts at nine and finishes at five. He lives near his job, so he walks to work. He doesn\'t like football, but he plays tennis on Saturdays. He has dinner with us every evening.', 8),
], cando=['I can make the third person (<i>-s / -es / -ies</i>).', 'I can make negatives with <i>don\'t / doesn\'t</i>.', 'I can ask questions with <i>do / does</i> and give short answers.'])

# ------------------------------------------------------------------ 4.2
sheet(P + '02-grammar-frequency-time', *MOD, 'Grammar', 'Adverbs of Frequency, Time &amp; at/in/on', 2, I, [
    sort('How often?', 'Write each adverb in the correct column (from 100 % to 0 %).', None, {
        'every time (100 %)': ['always'], 'most times': ['usually', 'often'], 'some times': ['sometimes'], 'never (0 %)': ['never']}, stage='Warm-up'),
    rewrite('Where does the adverb go?', 'Rewrite each sentence adding the adverb in brackets.', [
        ('I have breakfast at 7 am. (always)', 'I always have breakfast at 7 am.'), ('She is late for class. (never)', 'She is never late for class.'),
        ('We go to the cinema on Fridays. (usually)', 'We usually go to the cinema on Fridays.'), ('They eat out. (sometimes)', 'They sometimes eat out.'),
        ('He is tired in the morning. (often)', 'He is often tired in the morning.')],
            tip='<strong>Position:</strong> <i>before</i> the main verb (<i>I always have</i>) but <i>after</i> the verb <i>to be</i> (<i>She is never late</i>).'),
    match('What time is it?', 'Draw a line from each clock time to the words.', [
        ('7:00', "seven o'clock"), ('3:15', 'a quarter past three'), ('9:30', 'half past nine'), ('10:45', 'a quarter to eleven'), ('12:00', 'twelve o\'clock (midday)'), ('6:20', 'twenty past six')]),
    circle('at, in or on?', 'Circle the correct preposition.', [
        'I wake up {at*|in|on} 6:30.', "We don't have school {at|in|on*} Sundays.", 'My birthday is {at|in*|on} March.', 'They go on holiday {at|in*|on} the summer.',
        'The meeting is {at|in|on*} Monday morning.', 'I have lunch {at*|in|on} noon.', 'She studies {at|in*|on} the evening.', 'He goes to bed {at*|in|on} night.'], stage='Practice'),
    cloze('Routine cloze', 'Complete the text with an adverb of frequency or a preposition of time.', [
        'I [usually] get up early [in] the morning, [at] about 6:45. I [sometimes] go for a run before breakfast, but [often] I stay in bed a bit longer! [On] the weekend, I [always] have breakfast late, [at] around 10 am.'],
          bank='always · usually · often · sometimes · in · at · on'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('I go always to school by bus.', 'I always go to school by bus.'), ('She is always late not.', 'She is never late.'), ("I don't never eat meat.", 'I never eat meat.'),
        ('I get up in 7 o\'clock.', "I get up at 7 o'clock."), ('We have a party in Saturday.', 'We have a party on Saturday.'), ('It\'s 3 hours and a quarter.', "It's a quarter past three.")],
            stage='Challenge', tip=TRAPS + '<i>never</i> is already negative: no <i>don\'t</i>. Times use <i>at</i>, days <i>on</i>, months / seasons <i>in</i>.'),
    grid('Your week', 'Write how often you do each thing. Use an adverb and a full sentence.', ['Activity', 'Your sentence'], [
        ['get up early', ''], ['have breakfast at home', ''], ['go to bed late', ''], ['watch TV in the evening', ''], ['eat out on Fridays', ''], ['play sport on Sundays', '']],
         'Personal answers. Check: adverb before the verb (<i>I usually get up…</i>) or after <i>be</i>.', 6),
    write('Your day with a clock', 'Write 5 sentences about your day. Include times (<i>at 7:30</i>), parts of the day (<i>in the morning</i>) and at least two adverbs of frequency.', 5,
          'I usually get up at 7:15. I always have breakfast at 7:45. I go to work at 8:30 and I never arrive late. In the afternoon, I sometimes go for a walk. On Saturdays I often meet my friends.', 8),
], cando=['I can say how often I do things with <i>always, usually, often, sometimes, never</i>.', 'I can tell the time.', 'I can use <i>at</i> (times), <i>on</i> (days) and <i>in</i> (months, parts of the day).'])

# ------------------------------------------------------------------ 4.3
sheet(P + '03-vocabulary-routines-jobs', *MOD, 'Vocabulary', 'Daily Routines, Days, Months &amp; Jobs', 3, I, [
    match('Verb + noun', 'Draw a line from each verb to its natural ending.', [
        ('get', 'up'), ('have', 'breakfast'), ('brush', 'your teeth'), ('go', 'to bed'), ('do', 'homework'), ('have', 'a shower')], stage='Warm-up'),
    raw('Order the routine', 'Number the actions in a logical order, 1 to 6. The first one is done.',
        '<ol class="items" style="list-style:none;padding-left:0"><li>( &nbsp; ) have lunch</li><li>( &nbsp; ) go to bed</li><li>( 1 ) get up</li><li>( &nbsp; ) have dinner</li><li>( &nbsp; ) have breakfast</li><li>( &nbsp; ) go to work</li></ol>',
        'From top to bottom: 4, 6, 1, 5, 2, 3. (get up → have breakfast → go to work → have lunch → have dinner → go to bed)', 5),
    cross('Jobs crossword', 'Complete the crossword with jobs.', [('TEACHER', 3, 0, 'A'), ('NURSE', 1, 6, 'D'), ('DOCTOR', 0, 0, 'D'), ('CHEF', 3, 3, 'D')],
          {'TEACHER': 'Someone who teaches at a school.', 'NURSE': 'Someone who takes care of sick people in a hospital.', 'DOCTOR': 'Someone who works in a hospital and gives you medicine.', 'CHEF': 'Someone who cooks in a restaurant.'}),
    match('Who does what?', 'Draw a line from each job to what the person does.', [
        ('teacher', 'teaches students'), ('chef', 'cooks food in a restaurant'), ('driver', 'drives a bus or a taxi'), ('nurse', 'takes care of patients'), ('engineer', 'designs bridges and machines'), ('doctor', 'examines sick people')], stage='Practice'),
    fill('Days and months', 'Answer the questions.', [
        'What day comes after Wednesday? → [Thursday]', 'What are the two weekend days? → [Saturday] and [Sunday]', 'What is the first month of the year? → [January]', 'What month comes before December? → [November]',
        'What day comes before Friday? → [Thursday]', 'What month comes after June? → [July]'], long=False),
    circle('Odd one out', 'Circle the word that doesn\'t belong.', [
        '{Monday|Friday|March*|Sunday}', '{January|June|Tuesday*|October}', '{nurse|doctor|teacher|breakfast*}', '{get up|go to bed|have lunch|engineer*}', '{August|April|May|Saturday*}', '{brush your teeth|have a shower|get dressed|chef*}'], sep=' — ', stage='Challenge'),
    cloze('A day at work', 'Complete the text with words from the box.', [
        'Anna is a [nurse]. She [gets up] at 5:30 and [has] breakfast at 6. She [goes] to work by bus. She starts work at 7 am. She has [lunch] at one o\'clock. In the evening she has [dinner] with her family and goes to [bed] at ten.'],
          bank='nurse · gets up · has · goes · lunch · dinner · bed'),
    write('Your routine', 'Write 5 sentences about your daily routine. Use at least 4 routine verbs from the lesson (get up, have breakfast, go to work/school, do homework, go to bed…).', 5,
          'I get up at seven. I have a shower and I have breakfast. I go to school by bus. In the afternoon I do my homework. I go to bed at eleven.', 8),
], cando=['I can name daily routines with the right verb (<i>have breakfast, go to bed…</i>).', 'I can say the days of the week and the months.', 'I can name common jobs and what people do.'])

# ------------------------------------------------------------------ 4.4
RT = reading("Mariana is a nurse at a busy city hospital. She usually starts work at 7 am, so she gets up at half past five. At 6:30, she has a quick breakfast and leaves home at 6:45. Her shift begins at 7:00 with a meeting with the other nurses.",
             "During the morning, she checks on her patients and gives them their medicine. She has lunch at 1 pm, usually a sandwich in the hospital canteen. In the afternoon, she helps doctors with small procedures and talks to patients' families. Her shift finishes at 3 pm, but she sometimes stays later if it's busy. After work, she often goes to the gym before going home to relax.", head='A Day in the Life of a Nurse')
sheet(P + '04-reading-nurse-day', *MOD, 'Reading', 'A Day in the Life of a Nurse', 4,
      'Read the text <strong>once</strong> for the general idea. The <strong>times</strong> are your anchors: underline them. Then do the exercises.', [
    mcq('Choose the correct answer', 'Circle A, B or C.', [
        ('What time does Mariana get up?', ['6:30', '5:30', '7:00'], 1), ('What does she do at 7:00?', ['Has breakfast', 'Has lunch', 'Has a meeting'], 2),
        ('Where does she have lunch?', ['At home', 'In the hospital canteen', 'At the gym'], 1), ('What does she usually eat for lunch?', ['A sandwich', 'Pasta', 'Salad'], 0),
        ('What does she often do after work?', ['Goes shopping', 'Goes to the gym', 'Sleeps'], 1)], cols=1, stage='Understanding'),
    tf('True or False?', None, [
        ('Mariana always finishes work at exactly 3 pm.', False, 'sometimes she stays later'), ('She sometimes goes to the gym after work.', False, 'she often goes'),
        ("She talks to patients' families in the afternoon.", True, None), ('She leaves home at 6:45.', True, None), ('She has lunch at 1 pm.', True, None), ('She works in a small clinic.', False, 'a busy city hospital'),
        ('She gives her patients medicine in the morning.', True, None), ('She gets up at half past six.', False, 'half past five')]),
    grid('Mariana\'s day', 'Complete the schedule with times or activities.', ['Time', 'Activity'], [
        ['5:30', ''], ['', 'Has a quick breakfast'], ['6:45', ''], ['7:00', ''], ['', 'Has lunch'], ['3:00', '']],
         ['5:30: Gets up', '6:30: Has a quick breakfast', '6:45: Leaves home', '7:00: Has a meeting with the other nurses (shift begins)', '1:00 pm: Has lunch', '3:00: Her shift finishes'], 8),
    rewrite('Find the word', 'Find a word or phrase <em>in the text</em> for each meaning.', [
        ('A place in a hospital where you can eat →', 'canteen'), ('The time you work →', 'shift'), ('A person who is ill in hospital →', 'patient'),
        ('Half past five means 5:___ →', '30'), ('Not slow: a ___ breakfast →', 'quick')], arrow=' ', stage='Using the language'),
    rewrite('Answer the questions', 'Write full sentences.', [
        ('What time does Mariana start work?', 'She starts work at 7 am.'), ('What does she do in the morning?', 'She checks on her patients and gives them medicine.'),
        ('Does she work in a school?', "No, she doesn't. She works in a hospital."), ('When does her shift finish?', 'It finishes at 3 pm.'), ('Does she always finish at 3?', "No, she doesn't. She sometimes stays later.")]),
    match('Match the times and the events', None, [
        ('5:30', 'She gets up.'), ('6:30', 'She has breakfast.'), ('6:45', 'She leaves home.'), ('7:00', 'Her shift begins.'), ('1:00', 'She has lunch.'), ('3:00', 'Her shift finishes.')]),
    rewrite('Frequency adverbs', 'Rewrite each sentence with the adverb in brackets.', [
        ('She starts work at 7 am. (usually)', 'She usually starts work at 7 am.'), ('She stays later. (sometimes)', 'She sometimes stays later.'),
        ('She goes to the gym after work. (often)', 'She often goes to the gym after work.'), ('She is late. (never)', 'She is never late.'), ('She has a sandwich for lunch. (usually)', 'She usually has a sandwich for lunch.')]),
    write('Your day', 'Use Mariana\'s text as a model. Write 5 sentences about your day (or a day at your job / school) with times.', 5,
          "I usually get up at 7 am. I have breakfast at 7:30 and I leave home at 8. I start class at 9 am. I have lunch at 2 pm. After school, I often go to the library.", 8),
], cando=['I can find times and activities in a text about a daily routine.', 'I can answer true / false and write short answers.', 'I can use the text as a model to describe my own day.'], pre=RT)

# ------------------------------------------------------------------ 4.5
sheet(P + '05-writing-typical-day', *MOD, 'Writing', 'My Typical Day', 5,
      'Today you write about a typical day. First the sequencers (<i>First, Then, After that, Finally</i>), then the plan, then your paragraph.', [
    fill('Sequencers', 'Complete each sentence with <i>First, Then, After that</i> or <i>Finally</i>.', [
        '[First], I get up and have a shower.', '[Then], I have breakfast.', '[After that], I go to work.', '[Then], I have lunch at one o\'clock.', '[Finally], I go to bed at 11 pm.'],
         bank='First · Then · After that · Finally', stage='Warm-up', tip='Put the sequencer <strong>at the beginning</strong> of the sentence, followed by a comma: <i>First, I get up.</i>'),
    order('Put the words in order', None, [
        ('up / I / get / at / seven', 'I get up at seven.'), ('breakfast / have / I / usually / at / eight', 'I usually have breakfast at eight.'), ('Then / to / go / work / I / by bus', 'Then I go to work by bus.'),
        ('lunch / I / have / at / one', 'I have lunch at one.'), ('Finally / bed / go / I / to / at / eleven', 'Finally, I go to bed at eleven.')]),
    raw('Order the paragraph', 'These sentences are mixed up. Number them 1–5 to make a logical text.',
        '<ol class="items" style="list-style:none;padding-left:0"><li>( &nbsp; ) After that, I take the bus to school.</li><li>( &nbsp; ) Finally, I go to bed at 10:30.</li><li>( 1 ) First, I get up at 7 am and have a shower.</li><li>( &nbsp; ) Then I have breakfast with my family.</li><li>( &nbsp; ) In the afternoon, I do my homework and watch TV.</li></ol>',
        'From top to bottom: 3, 5, 1, 2, 4. (First → Then → After that → In the afternoon → Finally.)', 4, stage='Practice'),
    rewrite('Join the sentences', 'Make one sentence from the two. Use the word in brackets.', [
        ('I get up. I have a shower. (and)', 'I get up and have a shower.'), ('I like coffee. I don\'t like tea. (but)', "I like coffee but I don't like tea."),
        ('I have lunch. I go back to work. (then)', 'I have lunch. Then I go back to work.'), ('I work in a shop. I study at night. (and)', 'I work in a shop and I study at night.'),
        ('She gets up early. She is never tired. (but → write "but she is always tired")', 'She gets up early but she is always tired.')]),
    cloze('A typical day', 'Complete the paragraph with words from the box.', [
        'I usually [get up] at seven. [First], I have a shower. [Then] I have breakfast. [After that], I [go] to work by bus. I [always] have lunch at one o\'clock. [Finally], I go to bed at eleven.'],
          bank='get up · First · Then · After that · go · always · Finally'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('I am getting up at 7 every day.', 'I get up at 7 every day.'), ('At the morning I have breakfast.', 'In the morning I have breakfast.'), ('I go always to bed late.', 'I always go to bed late.'),
        ('Then, I am going to work.', 'Then, I go to work.'), ('I take a breakfast at 8.', 'I have breakfast at 8.'), ('First, I wake up at 7 o\'clock in the night.', 'First, I wake up at 7 in the morning.')],
            stage='Challenge', tip=TRAPS + 'Habits use the <strong>present simple</strong>, not <i>-ing</i>. And <i>have breakfast</i> (no article).'),
    grid('Plan your day', 'Complete the timeline with your own routine (words, not sentences).', ['Time', 'Activity'], [
        ['', ''], ['', ''], ['', ''], ['', ''], ['', ''], ['', '']], 'Personal answers.', 6),
    write('Write your paragraph', 'Using your timeline, write about your typical day in about 50 words. Use the present simple, sequencers and at least one adverb of frequency.', 6,
          "I usually get up at seven. First, I have a shower and I have breakfast with my family. Then I go to work by bus. I always have lunch at one o'clock. After that, I work until five. In the evening I sometimes go for a run. Finally, I go to bed at eleven.", 10)
], cando=['I can use <i>First, Then, After that, Finally</i> to organise a text.', 'I can describe my daily routine with times and adverbs.', 'I can plan, write and check a paragraph.'],
      checklist=['I used the present simple (not <i>-ing</i>).', 'I used sequencers at the start of sentences, with a comma.', 'I used times (<i>at 7 o\'clock</i>) and parts of the day (<i>in the morning</i>).', 'I used at least one adverb of frequency in the right place.', 'I checked spelling and capital letters.'])

# ------------------------------------------------------------------ 4.6
sheet(P + '06-review-module-4', *MOD, 'General Review', 'Module 4 Review — Daily Life', 6,
      'This is the review of Module 4. It uses only lessons 4.1–4.5: present simple, adverbs of frequency, time, <i>at / in / on</i>, routines and jobs.', [
    cloze('Grammar cloze', 'Use the verb in brackets (present simple), an adverb of frequency or <i>at / in / on</i>.', [
        'My sister [works] (work) as a teacher. She [doesn\'t like] (not / like) getting up early, but she [always gets up] (always / get up) at 6:45. She starts work [at] 8 am and finishes [at] 3 pm. [On] the weekend, she [usually sleeps] (usually / sleep) late.'], stage='Grammar'),
    circle('Circle the correct word', None, [
        'He {watch|watches*} TV every night.', '{Does*|Do} she work here?', "I {never*|don't never} go to bed late.", 'We have class {in|on*} Monday.', 'My birthday is {in*|on} May.', 'She {is always*|always is} late.']),
    match('Vocabulary: jobs and routines', 'Draw a line from each word to its description.', [
        ('teacher', 'Teaches students at school.'), ('nurse', 'Takes care of patients.'), ('chef', 'Cooks food in a restaurant.'), ('driver', 'Drives a bus or a taxi.'),
        ('get up', 'The first thing you do in the morning.'), ('brush your teeth', 'You do it with toothpaste.')], stage='Vocabulary'),
    cross('Review crossword', 'Complete the crossword.', [('MONDAY', 3, 0, 'A'), ('MORNING', 3, 0, 'D'), ('NURSE', 3, 2, 'D'), ('BREAKFAST', 0, 4, 'D')],
          {'MONDAY': 'The first day of the working week.', 'NURSE': 'Someone who takes care of patients.', 'MORNING': 'The first part of the day.', 'BREAKFAST': 'The first meal of the day.'}),
    mcq('Mini-reading', 'Read the text. Circle A, B or C.', [
        ('What does Ben do first in the morning?', ['Has breakfast', 'Gets up', 'Goes for a run'], 1), ('How does Ben usually go to work?', ['By bus', 'By bike', 'On foot'], 1),
        ('When does Ben take the bus?', ['Always', 'On rainy days', 'Never'], 1)], cols=1, stage='Reading and writing',
        pre=reading("Ben's morning always starts the same way: he gets up at 6 am, goes for a run, and then has a big breakfast. He never skips breakfast because he says it gives him energy for the day. He usually cycles to work, but on rainy days he takes the bus.")),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('She work in a bank.', 'She works in a bank.'), ('Do he like tea?', 'Does he like tea?'), ("I don't never eat fish.", 'I never eat fish.'), ('I go always to school by bus.', 'I always go to school by bus.'),
        ('We have class in Monday.', 'We have class on Monday.'), ('I take a shower at the morning.', 'I have a shower in the morning.')]),
    order('Order the words', None, [
        ('up / usually / He / gets / at / six', 'He usually gets up at six.'), ('does / lunch / What time / she / have / ?', 'What time does she have lunch?'),
        ('Then / go / I / to / work', 'Then I go to work.'), ("doesn't / early / My / get / sister / up", "My sister doesn't get up early."), ('always / She / late / is', 'She is always late.')]),
    write('Someone\'s day', "Write 4–5 sentences about someone else's daily routine (a friend or family member). Use the present simple, times and an adverb of frequency.", 5,
          'My father is a driver. He usually gets up at five. He starts work at six and he finishes at two. He never has lunch at home. In the evening he often watches football.', 10),
], cando=['I can use the present simple (positive, negative, questions).', 'I can use frequency adverbs, times and <i>at / in / on</i>.', 'I can talk about routines and jobs.'])
