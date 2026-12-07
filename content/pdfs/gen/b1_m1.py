import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../../scripts'))
from ws import *

I = "The exercises get harder step by step. Do them <strong>without</strong> looking at the lesson, then check the answer key and write your score in each box."
MOD = ('B1', 1, 'Consolidating Time')
P = 'b1/m1/'
TRAPS = '<strong>Watch out!</strong> '

# ------------------------------------------------------------------ 1.1
sheet(P + '01-grammar-present-perfect-simple-continuous', *MOD, 'Grammar', 'Present Perfect Simple vs Continuous', 1, I, [
    circle('Result or activity?', 'Circle the best option. Think: <strong>result</strong> (simple) vs <strong>duration / activity</strong> (continuous).', [
        "I {have written|have been writing*} emails all morning — I'm not finished yet.", 'She {has read*|has been reading} that book — she told me the ending.', 'They {have painted|have been painting*} the fence all afternoon; look at their clothes!',
        "He {has lost*|has been losing} his keys again — he can't find them anywhere.", 'I {have cooked*|have been cooking} three dishes today.', "It {has rained|has been raining*} for hours — the streets are flooded."], stage='Warm-up',
           tip='<strong>Simple</strong> = a finished result / a number: <i>I\'ve written three emails.</i> <strong>Continuous</strong> = an activity in progress or just stopped, often with <i>for / since / all day</i>: <i>I\'ve been writing emails all morning.</i>'),
    fill('Complete with the correct form', 'Use the present perfect <strong>simple</strong> or <strong>continuous</strong> of the verb in brackets.', [
        'How long [have] you [been learning] (learn) English?', 'I [have finished] (finish) my homework, so I can relax now.', 'Look, it [has been raining] (rain) — the streets are wet!', 'We [have visited] (visit) that museum twice this year.',
        'She [has been working] (work) here since 2019.', 'He [has broken] (break) his arm, so he can\'t play.'], long=True),
    match('Match the situation', 'Draw a line from each situation to the best sentence.', [
        ('Her eyes are red.', "She's been crying."), ('He has three trophies.', "He's won three competitions."), ('The kitchen smells of onions.', "Someone's been cooking."), ('The report is on my desk.', "I've finished it."),
        ('She is out of breath.', "She's been running."), ('The window is open.', "Someone's opened it.")], stage='Practice'),
    rewrite('Correct the mistake', 'Each sentence has one mistake. Write the correct sentence.', [
        ('I have been finishing the report — here it is.', "I've finished the report — here it is."), ('She has cooked all day and she\'s exhausted.', "She's been cooking all day and she's exhausted."),
        ('How many books have you been reading this year?', 'How many books have you read this year?'), ('I have been knowing him for years.', "I've known him for years."), ('He has been breaking his leg.', 'He has broken his leg.')], arrow=' →<br>'),
    dialog('Catch-up chat', 'Complete the conversation with the present perfect simple or continuous.', [
        ('Ana', 'You look tired! What [have] you [been doing] (do)?'), ('Ben', 'I [have been decorating] (decorate) the flat all week. I [have painted] (paint) the living room and the bedroom.'),
        ('Ana', 'How long [have] you [been] (be) in the new flat?'), ('Ben', 'We [have lived] (live) here since March, but we [haven\'t finished] (not / finish) yet.')], stage='Challenge'),
    order('Order the words', None, [
        ('been / for / have / waiting / You / hours', 'You have been waiting for hours.'), ('many / How / you / have / read / books / ?', 'How many books have you read?'), ("been / She / hasn't / feeling / well / lately", "She hasn't been feeling well lately."),
        ("just / I've / the / finished / report", "I've just finished the report."), ('How / been / long / has / she / studying / ?', 'How long has she been studying?')]),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('I am living here since 2020.', "I've been living here since 2020."), ('I know her for five years.', "I've known her for five years."), ('How long are you waiting?', 'How long have you been waiting?'), ('She has been to buy a car.', 'She has bought a car.'),
        ('I have been in the gym this morning.', "I've been to the gym this morning."), ("I haven't been sleeping since yesterday.", "I haven't slept since yesterday.")],
            tip=TRAPS + 'Spanish uses the present (<i>vivo aquí desde 2020</i>); English needs the <strong>present perfect</strong> (<i>I\'ve lived / been living here since 2020</i>). Stative verbs (<i>know, have, be</i>) do not use the continuous.'),
    write('About you', 'Answer with true information. Write 5 sentences about what you have been doing recently and what you have achieved. Use both forms.', 5,
          "I've been studying English for two years. This week I've been preparing for an exam. I've read three books this month. I've been learning to cook, and I've made five new dishes. I've been feeling tired lately.", 8),
], cando=['I can choose between present perfect simple and continuous.', 'I can talk about results and activities.', 'I can use <i>for</i> and <i>since</i> with duration.'])

# ------------------------------------------------------------------ 1.2
sheet(P + '02-grammar-for-since-used-to', *MOD, 'Grammar', 'for / since / just / already / yet &amp; used to', 2, I, [
    fill('for or since?', 'Complete with <i>for</i> or <i>since</i>.', [
        'I\'ve lived in this city [for] five years.', 'She\'s worked here [since] 2019.', 'We haven\'t spoken [for] a long time.', 'He\'s been awake [since] 6 am.', 'They have been married [for] ten years.', 'I haven\'t seen him [since] Monday.'], stage='Warm-up', cols=1,
         tip='<strong>for</strong> + a period (<i>for two years</i>). <strong>since</strong> + a starting point (<i>since 2019, since Monday</i>). <strong>just / already / yet</strong> go with the present perfect: <i>I\'ve just…, I\'ve already…, Have you…yet?</i> <strong>used to + verb</strong> = past habit that has stopped.'),
    fill('just, already or yet?', 'Complete each sentence with <i>just, already</i> or <i>yet</i>.', [
        'I\'ve [just] finished my lunch — five minutes ago!', 'Have you called her [yet]?', 'Don\'t tell him — he [already] knows! I\'ve [already] told him.', 'I haven\'t seen that film [yet], but I want to.', 'She has [just] arrived — she\'s still in the hall.',
        'Are you ready [yet]?'], long=True),
    rewrite('used to', 'Rewrite each sentence using <i>used to</i> or <i>didn\'t use to</i>.', [
        ('I lived in a small village when I was young, but not anymore.', 'I used to live in a small village.'), ('She played tennis every weekend as a teenager.', 'She used to play tennis every weekend.'),
        ("They didn't like vegetables as children.", "They didn't use to like vegetables."), ('He smoked, but he stopped last year.', 'He used to smoke.'), ('We went to the beach every summer when I was a child.', 'We used to go to the beach every summer.')], arrow=' →<br>', stage='Practice'),
    circle('Choose the correct option', None, [
        'I {used to|use to*} go there as a kid — but I {used|use*} to hate it.'.replace(' — but I {used|use*} to hate it', ''), 'Did you {used to|use to*} play an instrument?', "She {didn't used to|didn't use to*} like coffee.", "I've lived here {for*|since} three years.",
        "I've lived here {for|since*} 2022.", 'Have you finished {already|yet*}?', "He's {just*|yet} gone out — you can catch him."]),
    cloze('A life story', 'Complete the text with words from the box.', [
        'I\'ve lived in this flat [for] three years now — I moved here [in] 2023. I [used] to live with my parents, but now I live alone. I\'ve [already] decorated the living room, but I haven\'t finished the kitchen [yet]. I\'ve [just] bought a new sofa!'],
          bank='for · in · used · already · yet · just', stage='Challenge'),
    match('Beginnings and endings', 'Draw a line from each beginning to its ending.', [
        ('I used to live in Seville,', 'but now I live in Madrid.'), ("I've just got home,", "so I haven't had dinner yet."), ('She has worked here since 2018,', 'so she knows everyone.'), ("We haven't met for years,", 'but we write every month.'), ("He's already left,", "so you can't talk to him.")]),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('I live here since 2020.', "I've lived here since 2020."), ('I know her since five years.', "I've known her for five years."), ('I used to going to school by bus.', 'I used to go to school by bus.'), ('Did you used to play football?', 'Did you use to play football?'),
        ("I haven't finished already.", "I haven't finished yet."), ('She has gone out yet.', 'She has already gone out.')], tip=TRAPS + '<i>desde hace + period</i> = <i>for</i>; <i>desde + point</i> = <i>since</i>. After <i>did / didn\'t</i> we write <i>use to</i> (no -d).'),
    write('Then and now', 'Write 5 sentences about how your life has changed. Use <i>used to, for, since, just / already / yet</i>.', 5,
          "I used to live in a small town, but now I live in the city. I've lived here since 2022. I used to walk to school; now I take the bus. I've already made new friends. I haven't visited my old town yet.", 8),
], cando=['I can use <i>for</i> and <i>since</i>.', 'I can use <i>just, already</i> and <i>yet</i>.', 'I can talk about past habits with <i>used to</i>.'])

# ------------------------------------------------------------------ 1.3
sheet(P + '03-vocabulary-life-changes', *MOD, 'Vocabulary', 'Habits, Routines &amp; Life Changes', 3, I, [
    match('Phrasal verb and meaning', 'Draw a line from each phrasal verb to its meaning.', [
        ('get used to', 'To become familiar and comfortable with something new.'), ('give up', 'To stop doing something completely.'), ('take up', 'To start a new hobby or activity.'), ('carry on', 'To continue doing something.'),
        ('cut down on', 'To reduce the amount of something.'), ('settle down', 'To start a calm, stable life.')], stage='Warm-up'),
    fill('Complete with the correct phrasal verb', 'Use the correct form of the phrasal verbs above.', [
        'I\'ve recently [taken up] yoga — I go twice a week now.', 'It took me months to [get used to] the new schedule at work.', 'She [gave up] smoking last year and feels much healthier now.', 'Even though it was difficult, they [carried on] with the project.',
        'I\'m trying to [cut down on] sugar.', 'After years of travelling, he finally [settled down].'], long=True),
    match('Life-change collocations', 'Draw a line from each verb to the best noun phrase.', [
        ('change', 'your career'), ('make', 'a difficult decision'), ('face', 'a new challenge'), ('adapt to', 'a new environment'), ('take', 'a big risk'), ('set', 'a new goal')], stage='Practice'),
    wordsearch('Life changes word search', 'Find the words in the grid.', ['career', 'challenge', 'habit', 'routine', 'decision', 'risk', 'goal', 'change'], size=12),
    cross('Change crossword', 'Complete the crossword.', [('ADAPT', 0, 0, 'A'), ('ACHIEVE', 0, 0, 'D'), ('ALTER', 0, 2, 'D'), ('TARGET', 0, 4, 'D')],
          {'ADAPT': 'To change to fit a new situation.', 'ACHIEVE': 'To succeed in doing something you wanted.', 'ALTER': 'To change something a little.', 'TARGET': 'A goal you want to reach.'}, stage='Challenge'),
    circle('Odd one out', 'Circle the word that doesn\'t belong.', [
        '{take up|give up|carry on|career*}', '{habit|routine|custom|risk*}', '{challenge|obstacle|difficulty|salary*}', '{adapt|adjust|get used to|refuse*}', '{move|relocate|settle|keep*}'], sep=' — '),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('I am used to get up early.', "I'm used to getting up early."), ('I have left smoking.', 'I have given up smoking.'), ('I took a decision.', 'I made a decision.'), ('I am agree to change.', 'I agree to change.'),
        ('I got used to wake up early.', 'I got used to waking up early.'), ('She has done a big change.', 'She has made a big change.')],
            tip=TRAPS + '<i>get used to</i> + <strong>-ing</strong>; <i>used to</i> + <strong>base verb</strong>. <i>Make</i> a decision / a change; <i>give up</i> (not <i>leave</i>) a habit.'),
    write('A change in your life', 'Answer with your own information, using at least three phrasal verbs from this sheet.', 5,
          "Last year I took up running and I've almost given up junk food. At first I couldn't get used to getting up early, but now I enjoy it. I'm cutting down on coffee, and I'm going to carry on until I run a marathon.", 8),
], cando=['I can use phrasal verbs for habits and changes.', 'I can use collocations about life changes.', 'I can describe a change in my life.'])

# ------------------------------------------------------------------ 1.4
RT = reading("I've had to learn a completely new skill out of necessity, since I'm no longer living with my family. It felt strange at first, but I'm getting more confident in the kitchen every week.", head='Text A') + reading(
    "Since the company announced the new remote policy, I've been adjusting to a very different daily routine. I do miss the office atmosphere, though.", head='Text B') + reading(
    "I decided to leave my safe, well-paid job to try something completely different. It's a big risk, but I finally feel in control of my own future.", head='Text C') + reading(
    "I've always loved reading, and I've recently joined a book club that meets every month to discuss a new title.", head='Text D') + reading(
    "I surprised even myself by finishing a race I never believed I could do. Taking up this new hobby has changed how I see my own limits.", head='Text E')
sheet(P + '04-reading-life-changes', *MOD, 'Reading', 'People and Their Life Changes', 4,
      'Read the five texts (A–E). Then match each description to the text that fits. <strong>There is one extra text</strong> you do not need.', [
    match('Match the person to the text', 'Draw a line from each person to the text that best describes their situation. One text is extra.', [
        ('Noah has just given up a stable office job to start his own small business.', 'Text C'), ('Grace has been learning to cook since she moved out of her parents\' house.', 'Text A'),
        ('Yusuf has recently taken up running and has completed his first 10 km race.', 'Text E'), ('Amara has been getting used to working from home since her company changed its policy.', 'Text B')], stage='Understanding'),
    mcq('Choose the correct answer', 'Circle A, B or C.', [
        ('Why did the writer of Text A learn to cook?', ['They love food', 'They had to', 'They want to open a restaurant'], 1), ('How does the writer of Text B feel?', ['Happy with everything', 'They miss the office', 'Angry at the company'], 1),
        ('The writer of Text C feels…', ['in control of their future', 'worried all the time', 'sorry about the decision'], 0), ('The writer of Text E has learned…', ['that running is easy', 'about their own limits', 'to avoid races'], 1)], cols=1),
    tf('True or False?', None, [
        ('Text A: The writer lives with their family.', False, 'no longer living with family'), ('Text B: The writer has no problems adapting.', False, 'they miss the office'), ('Text C: The job was badly paid.', False, 'well-paid'),
        ('Text D: The book club meets every week.', False, 'every month'), ('Text E: The writer never thought they could finish a race.', True, None)]),
    rewrite('Vocabulary in context', 'Find a word or phrase in texts A–E with the same meaning.', [
        ('Because it was necessary (Text A) →', 'out of necessity'), ('Getting more used to something (Text B) →', 'adjusting to'), ('A chance that something bad might happen (Text C) →', 'risk'),
        ('Not surprising to yourself, but to others (Text E) →', 'surprised even myself'), ('Safe and certain (Text C) →', 'safe')], arrow=' ', stage='Using the language'),
    fill('Verb forms', 'Write the correct form of the verb.', [
        'Grace [has been learning] (learn) to cook since last year.', 'Noah [has given up] (give up) his office job.', 'Yusuf [has taken up] (take up) running recently.', 'Amara [has been working] (work) from home since the policy changed.'], long=True),
    cloze('Summary', 'Complete the summary with words from the box.', [
        'All five people have gone through a [change]. Some of them, like Noah, took a [risk]; others, like Grace, had to [learn] something new. Yusuf took up a new [hobby], and Amara is [adjusting] to a new routine.'], bank='change · risk · learn · hobby · adjusting'),
    rewrite('Your opinion', 'Answer in a full sentence.', [
        ('Which person do you admire most? Why?', 'I admire Noah because he took a big risk.'), ('Which change would be hardest for you?', 'Working from home would be hardest because I like meeting people.'),
        ('What new thing have you tried recently?', "I've recently started learning to swim.")], arrow=' →<br>'),
    write('Your text', 'Write a short text (4–5 sentences) like those above about a change in your life. Use the present perfect and a phrasal verb.', 5,
          "I've recently taken up cycling, and I've already completed my first long route. I used to take the bus everywhere. It was strange at first, but I'm getting more confident every week.", 8),
], cando=['I can match short texts to descriptions.', 'I can understand life-change vocabulary in context.', 'I can write a short text about a change.'], pre=RT)

# ------------------------------------------------------------------ 1.5
MODEL = '<div class="reading-text"><p>Two years ago I moved to a new city for work, and at first everything felt strange. <u>However</u>, I soon started to make friends and learn the language. <u>In addition</u>, I took up cycling, which I used to hate. <u>As a result</u>, I feel much more confident and independent. <u>Since then</u>, I have been exploring a new neighbourhood every weekend. I have never regretted the move.</p></div>'
sheet(P + '05-writing-cohesive-paragraph', *MOD, 'Writing', 'A Change in Your Life', 5,
      'Today you write a cohesive paragraph (90–100 words). A good paragraph has <strong>one main idea</strong>, linked by connectors. Read the model and note the <u>underlined</u> connectors.', [
    match('Connectors and functions', 'Draw a line from each connector to its function.', [
        ('However', 'contrast'), ('In addition', 'add information'), ('As a result', 'show the consequence'), ('Since then', 'link to the present'), ('At first', 'the beginning'), ('In the end', 'the conclusion')], stage='Warm-up'),
    fill('Complete with a connector', 'Complete each sentence with <i>However, In addition, As a result</i> or <i>Since then</i>.', [
        'I moved to a new city for work. [Since then], I\'ve made several good friends.', 'The change was difficult at first. [However], I\'ve grown a lot as a person.', 'I lost my job unexpectedly. [As a result], I decided to start studying again.',
        'I started that course two years ago. [Since then], I\'ve completed three more.', 'It is a great city. [In addition], the people are very friendly.'], long=True),
    rewrite('Join the ideas', 'Join the two sentences with the connector in brackets.', [
        ('I was nervous. I enjoyed the first day. (However)', 'I was nervous. However, I enjoyed the first day.'), ('I lost my job. I started my own business. (As a result)', 'I lost my job. As a result, I started my own business.'),
        ('I joined a gym. I joined a book club. (In addition)', 'I joined a gym. In addition, I joined a book club.')], arrow=' →<br>', stage='Practice'),
    circle('Cohesion', 'Choose the best connector.', [
        'I used to be shy. {However*|As a result}, I now enjoy meeting people.', 'I took up running. {Since then*|However}, I\'ve lost five kilos.', 'I was ill, {so*|but} I stayed in bed.', 'He is clever. {In addition*|However}, he works hard.', 'I didn\'t like the city at first. {However*|In addition}, I love it now.']),
    cloze('Complete the model', 'Complete the paragraph with words from the box.', [
        'Two years ago I [moved] to a new city for work, and at [first] everything felt strange. However, I soon started to make [friends]. In [addition], I took up cycling, which I used to hate. As a [result], I feel much more confident. [Since] then, I have been exploring a new neighbourhood every weekend.'],
          bank='moved · first · friends · addition · result · Since', stage='Challenge'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('In the beginning, but I liked it.', 'At first, I didn\'t like it, but I do now.'), ('Since then I live in Madrid.', "Since then I have lived in Madrid."), ('I have moved here before two years.', 'I moved here two years ago.'),
        ('I am agree that change is good.', 'I agree that change is good.'), ('Also, I started a course.', 'In addition, I started a course.'), ('At the end, I am happy.', "In the end, I'm happy.")]),
    grid('Plan your paragraph', 'Complete your plan with words or short phrases.', ['Point', 'Your ideas'], [
        ['What changed?', ''], ['Why did it happen / how did you feel at first?', ''], ['What has happened since then?', ''], ['How do you feel about it now?', ''], ['Connectors to use', '']], 'Personal answers.', 5),
    write('Write your paragraph', 'Write a cohesive paragraph of 90–100 words about a change in your life. Use the present perfect (simple and continuous), <i>used to</i> and at least two connectors.', 10,
          "Two years ago I moved to a new city for work, and at first everything felt strange. I used to live with my family, so I had to learn to cook and manage my money. However, I soon started to make friends. In addition, I took up cycling, which I used to hate. As a result, I feel much more confident. Since then, I have been exploring a new neighbourhood every weekend. I have never regretted the move.", 12),
], cando=['I can write a cohesive paragraph.', 'I can use connectors to link ideas.', 'I can use present perfect and <i>used to</i> in writing.'],
      checklist=['My paragraph has one main idea and a clear beginning and end.', 'I used at least two connectors (<i>However, As a result, Since then…</i>).', 'I used the present perfect (simple and continuous).', 'I used <i>used to</i> for a past habit.', 'I wrote 90–100 words and checked spelling and punctuation.'], pre=MODEL)

# ------------------------------------------------------------------ 1.6
sheet(P + '06-review-module-1', *MOD, 'General Review', 'Module 1 Review — Consolidating Time', 6,
      'This is the review of Module 1. It uses only lessons 1.1–1.5: present perfect simple and continuous, <i>for / since / just / already / yet, used to</i>, phrasal verbs for change and cohesive writing.', [
    cloze('Grammar cloze', 'Complete with the present perfect (simple or continuous), <i>for / since / just / already / yet</i> or <i>used to</i>.', [
        'I [have lived] (live) in this flat [for] three years. I [used] to live with roommates, but now I live alone. I [have just painted] (just / paint) the walls, so they\'re still wet! I haven\'t finished the bathroom [yet], but I\'ve [already bought] (already / buy) new furniture for the bedroom.'], stage='Grammar'),
    circle('Circle the correct form', None, [
        "I've {worked|been working*} all day and I'm tired.", 'She has {lived|been living} here {for|since*} 2019.', 'I {use|used*} to play the piano when I was a child.', 'Have you finished {already|yet*}?', "We've {just*|yet} arrived.", "How many pages have you {written*|been writing}?"]),
    match('Vocabulary: habits and change', 'Draw a line from each phrasal verb to its meaning.', [
        ('take up', 'To start a new activity.'), ('give up', 'To stop doing something.'), ('get used to', 'To become comfortable with something new.'), ('carry on', 'To continue.'), ('cut down on', 'To reduce.'), ('settle down', 'To start a stable life.')], stage='Vocabulary'),
    mcq('Mini-reading', 'Read the text. Circle A, B or C.', [
        ('What has Elif recently started doing?', ['Cooking', 'Painting', 'Running'], 1), ('What did Elif use to believe about herself?', ["That she wasn't creative", 'That she was very talented', 'That she hated art'], 0), ('How does Elif feel now?', ['Unsure', 'She is proving herself wrong', 'Bored'], 1)], cols=1, stage='Reading and writing',
        pre=reading("Elif has just taken up painting, something she's wanted to do for years. She used to think she wasn't creative, but she's been proving herself wrong every week in her classes.", head="Elif's story")),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('I live here since 2020.', "I've lived here since 2020."), ('I used to going to school by bus.', 'I used to go to school by bus.'), ('I have been knowing him for years.', "I've known him for years."), ('I took a decision.', 'I made a decision.'),
        ("I haven't finished already.", "I haven't finished yet."), ('I am used to get up early.', "I'm used to getting up early.")]),
    order('Order the words', None, [
        ('been / She / for / has / working / years / here', 'She has been working here for years.'), ('used / He / smoke / to', 'He used to smoke.'), ('just / I\'ve / up / yoga / taken', "I've just taken up yoga."),
        ('How / have / been / long / you / learning / ?', 'How long have you been learning?'), ("yet / haven't / We / eaten", "We haven't eaten yet.")]),
    write('Habits then and now', 'Write 4 sentences about a habit you used to have and one you have now, using <i>used to</i> and the present perfect.', 5,
          "I used to eat a lot of sweets, but I've given them up. I've been going to the gym since January. I used to hate vegetables; now I've been cooking healthy meals every day. I haven't missed a single class yet.", 8),
], cando=['I can use present perfect, <i>for / since</i> and <i>used to</i>.', 'I can use phrasal verbs for change.', 'I can write a short cohesive text.'])
