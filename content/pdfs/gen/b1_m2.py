import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../../scripts'))
from ws import *

I = "The exercises get harder step by step. Do them <strong>without</strong> looking at the lesson, then check the answer key and write your score in each box."
MOD = ('B1', 2, 'Futures &amp; Real Conditions')
P = 'b1/m2/'
TRAPS = '<strong>Watch out!</strong> '

# ------------------------------------------------------------------ 2.1
sheet(P + '01-grammar-futures-first-conditional', *MOD, 'Grammar', 'Futures Review &amp; First Conditional', 1, I, [
    circle('Choose the best future form', None, [
        'Look at those clouds! It {will rain|is going to rain*} soon.', "We {are meeting*|will meet} the architect at 10 am on Tuesday — it's in my calendar.", 'I think technology {will change*|is changing} our lives even more in the future.',
        "I've decided — I {am going to apply*|will apply} for that job.", 'A: There\'s no milk. B: I {will buy*|am going to buy} some.', 'The train {leaves*|will leave} at 7:45 tomorrow (timetable).'], stage='Warm-up',
           tip='<strong>First conditional:</strong> <i>if + present simple, will + base verb</i> for real, possible situations: <i>If we recycle more, the planet will be cleaner.</i>'),
    rewrite('Form the first conditional', 'Join the two ideas using the first conditional.', [
        ("You don't recycle. The planet suffers.", "If you don't recycle, the planet will suffer."), ('We use less plastic. The oceans get cleaner.', 'If we use less plastic, the oceans will get cleaner.'),
        ("Governments don't act. Climate change gets worse.", "If governments don't act, climate change will get worse."), ('You study hard. You pass the exam.', 'If you study hard, you will pass the exam.'),
        ('I miss the bus. I\'m late.', "If I miss the bus, I'll be late.")], arrow=' →<br>'),
    fill('Complete the conditional', 'Complete with the correct form of the verb in brackets.', [
        'If it [rains] (rain) tomorrow, we [will cancel] (cancel) the trip.', 'She [will be] (be) happy if she [passes] (pass) the exam.', 'If you [don\'t charge] (not / charge) your phone, it [will die] (die) soon.',
        'If they [invest] (invest) in solar power, energy [will become] (become) cheaper.', 'What [will] you [do] (do) if you [lose] (lose) your job?'], long=True, stage='Practice'),
    match('Conditions and results', 'Draw a line from each condition to the best result.', [
        ('If you heat ice,', 'it will melt.'), ("If we don't protect forests,", 'many animals will disappear.'), ('If I get a good grade,', "I'll apply to university."), ("If the weather is bad,", "we'll stay at home."),
        ('If you use public transport,', 'you will save money.')]),
    order('Order the words', None, [
        ('you / If / miss / the / train / will / late / be / you', 'If you miss the train, you will be late.'),
        ('will / If / rains / it / stay / we / home / at', 'If it rains, we will stay at home.'), ('study / pass / If / you / will / exam / you / the', 'If you study, you will pass the exam.'),
        ('see / I / If / I / her / will / tell / you', "If I see her, I'll tell you."), ('will / happen / What / if / fails / the / plan', 'What will happen if the plan fails?')], stage='Challenge'),
    dialog('Predictions', 'Complete the dialogue.', [
        ('Eva', 'If we [keep] (keep) using so much plastic, the oceans [will be] (be) full of rubbish.'), ('Leo', 'I know. But if governments [ban] (ban) plastic bags, things [will improve] (improve).'),
        ('Eva', 'I [am going to] (go) shopping tomorrow with my own bag!'), ('Leo', 'Good idea. I think more people [will] (do) the same soon.')]),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('If it will rain, we will stay at home.', 'If it rains, we will stay at home.'), ("If I will see her, I'll tell her.", "If I see her, I'll tell her."), ('If you will study, you will pass.', 'If you study, you will pass.'),
        ('I will call you if I will have time.', 'I will call you if I have time.'), ("If you don't hurry, you will to be late.", "If you don't hurry, you will be late."), ('When I will arrive, I call you.', "When I arrive, I'll call you.")],
            tip=TRAPS + 'In Spanish we say <i>si llueve</i> (present) and <i>nos quedaremos</i> (future): English uses <strong>present simple after if</strong>, <strong>will in the result</strong>. Never <i>if + will</i> for the condition.'),
    write('Your predictions', 'Write 3 first-conditional sentences about the environment or technology.', 3,
          "If we reduce plastic, the oceans will get cleaner. If companies invest in solar energy, bills will go down. If everyone uses public transport, the air will be less polluted.", 8),
], cando=['I can choose the right future form.', 'I can make first-conditional sentences.', 'I can avoid <i>will</i> after <i>if</i>.'])

# ------------------------------------------------------------------ 2.2
sheet(P + '02-grammar-time-clauses', *MOD, 'Grammar', 'when / unless / as soon as / before / after', 2, I, [
    fill('Complete with the correct tense', 'Remember: <strong>no <i>will</i></strong> in the time clause after <i>when / as soon as / before / after / until / unless</i>.', [
        'I\'ll call you as soon as I [arrive] (arrive).', 'We won\'t leave until she [gets] (get) here.', 'Unless it [rains] (rain), we\'ll have the picnic outside.', 'Before you [leave] (leave), please turn off the lights.',
        'I\'ll tell him when I [see] (see) him.', 'After we [finish] (finish) dinner, we\'ll watch a film.'], long=True, stage='Warm-up',
         tip='<strong>unless</strong> = <i>if … not</i>. In time clauses use the <strong>present simple</strong> for the future: <i>I\'ll text you when I arrive</i> (not <i>when I will arrive</i>).'),
    rewrite('unless or if…not?', 'Rewrite each sentence with <i>unless</i>, keeping the same meaning.', [
        ("If you don't hurry, you'll miss the bus.", "Unless you hurry, you'll miss the bus."), ("We won't go if it doesn't stop raining.", "We won't go unless it stops raining."), ("If she doesn't call, I'll be worried.", "Unless she calls, I'll be worried."),
        ("I won't go if you don't come with me.", "I won't go unless you come with me."), ("If we don't leave now, we'll be late.", "Unless we leave now, we'll be late.")], arrow=' →<br>'),
    circle('Choose the correct form', None, [
        "I'll call you when I {arrive*|will arrive}.", "{Before*|Unless} you leave, switch off the lights.", "Unless you {don\'t study|study*}, you won\'t pass.", "As soon as she {will finish|finishes*}, she'll go home.",
        "I won't leave until you {come*|will come}.", "After I {will get|get*} home, I'll cook dinner."], stage='Practice'),
    rewrite('Join the sentences', 'Join each pair with the connector in brackets.', [
        ("I'll finish my work. I'll go home. (as soon as)", "I'll go home as soon as I finish my work."), ("I'll check my email. I'll leave the office. (before)", "I'll check my email before I leave the office."),
        ("We'll have dinner. We'll watch the film. (after)", "After we have dinner, we'll watch the film."), ("I'll wait. You come back. (until)", "I'll wait until you come back."), ("It stops raining. We'll go out. (when)", "When it stops raining, we'll go out.")], arrow=' →<br>'),
    match('Beginnings and endings', 'Draw a line from each beginning to the best ending.', [
        ("I'll call you as soon as", "I get to the station."), ("We won't start until", 'everyone has arrived.'), ("Unless you leave now,", "you'll miss your train."), ('Before you go out,', 'take an umbrella.'), ("After I finish this report,", "I'll have lunch.")]),
    cloze('Timeline', 'Complete the text with the correct form of the verbs in brackets.', [
        'My plan for tomorrow: I [will wake up] (wake up) at seven, and as soon as I [get] (get) up, I [will make] (make) coffee. Before I [leave] (leave) home, I [will check] (check) the weather. If it [rains] (rain), I [will take] (take) an umbrella.'], stage='Challenge'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ("I'll call you when I will arrive.", "I'll call you when I arrive."), ('Unless you will hurry, you will miss it.', "Unless you hurry, you'll miss it."), ("Unless you don't hurry, you'll be late.", "Unless you hurry, you'll be late."),
        ('I wait until you will come.', "I'll wait until you come."), ('When I arrive tomorrow, I called you.', "When I arrive tomorrow, I'll call you."), ('After I will finish, I go.', "After I finish, I'll go.")],
            tip=TRAPS + 'Spanish uses the subjunctive (<i>cuando llegue, en cuanto termine</i>); English uses the <strong>present simple</strong>. <i>Unless</i> already has a negative meaning: never <i>unless … not</i>.'),
    write('Your plans', 'Complete with your own true information (write full sentences).', 4,
          "I'll feel relieved when the exams are over. I won't be happy unless I pass all my subjects. As soon as I finish university, I'll look for a job. Before I travel, I'll save some money.", 8),
], cando=['I can use the present simple after <i>when, as soon as, before, after</i>.', 'I can use <i>unless</i> correctly.', 'I can plan the future with time clauses.'])

# ------------------------------------------------------------------ 2.3
sheet(P + '03-vocabulary-environment-technology', *MOD, 'Vocabulary', 'Environment &amp; Technology', 3, I, [
    match('Problem and solution', 'Draw a line from each problem to the best solution.', [
        ('air pollution', 'using public transport'), ('plastic waste', 'recycling more'), ('deforestation', 'planting more trees'), ('climate change', 'reducing carbon emissions'), ('water shortage', 'saving water at home'), ('energy crisis', 'investing in renewable energy')], stage='Warm-up'),
    fill('Technology vocabulary', 'Complete with a word from the box.', [
        'Solar and wind power are examples of [renewable energy].', 'I downloaded a new [app] to track my sleep.', 'My smartwatch is a wearable [device].', '[Artificial intelligence] is used in many chatbots today.', 'Smart homes use [sensors] to save energy.', 'Electric cars have a large [battery].'], long=True,
         bank='app · artificial intelligence · renewable energy · device · sensors · battery'),
    wordsearch('Green word search', 'Find the words in the grid.', ['recycle', 'pollution', 'solar', 'energy', 'forest', 'waste', 'climate', 'planet'], size=12, stage='Practice'),
    cross('Environment crossword', 'Complete the crossword.', [('RENEWABLE', 0, 0, 'A'), ('RECYCLE', 0, 0, 'D'), ('NATURE', 0, 2, 'D'), ('WASTE', 0, 4, 'D'), ('BATTERY', 0, 6, 'D'), ('ENERGY', 0, 8, 'D')],
          {'RENEWABLE': 'Energy from sun or wind is ___ energy.', 'RECYCLE': 'Use materials again instead of throwing them away.', 'NATURE': 'Plants, animals and the world around us.', 'WASTE': 'Things you throw away.', 'BATTERY': 'It stores power in a phone or electric car.', 'ENERGY': 'Power to make machines work.'}),
    circle('Odd one out', 'Circle the word that doesn\'t belong.', [
        '{solar power|wind power|coal*|recycling}', '{smartphone|laptop|forest*|tablet}', '{pollution|deforestation|climate change|recycling*}', '{app|software|device|waste*}', '{drought|flood|storm|solar*}'], sep=' — ', stage='Challenge'),
    rewrite('Opinion sentences', 'Complete each sentence with your own idea (a full sentence).', [
        ("The biggest environmental problem is…", 'The biggest environmental problem is plastic waste.'), ('Technology can help the planet because…', 'Technology can help the planet because it can save energy.'), ('I could not live without my…', 'I could not live without my smartphone.')], arrow=' ', ),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('The contamination is a big problem.', 'Pollution is a big problem.'), ('We must take care of the environment.', 'We must protect the environment. (take care of is also fine)'), ('I recycle the garbage in the container.', 'I put the rubbish in the recycling bin.'),
        ('The technologies is changing fast.', 'Technology is changing fast.'), ('The global warming is serious.', 'Global warming is serious.'), ('I have a new device of music.', 'I have a new music device.')],
            tip=TRAPS + 'No article with general nouns (<i>pollution, technology, global warming</i>). <i>contaminación</i> = <i>pollution</i>; <i>basura</i> = <i>rubbish / waste</i>.'),
    write('Your opinion', 'Write 4 sentences: what you do to help the environment, and which technology you could not live without.', 4,
          "I recycle paper and glass, and I try to use public transport. I never buy bottled water. I could not live without my phone because I use it to study, to travel and to talk to my family.", 8),
], cando=['I can name environmental problems and solutions.', 'I can use technology vocabulary.', 'I can give my opinion about the environment.'])

# ------------------------------------------------------------------ 2.4
RT = reading("Experts predict that cities will look very different in 30 years. If governments invest enough in renewable energy, most buildings will run entirely on solar and wind power. Electric vehicles will probably replace most petrol cars, and public transport will become faster and more efficient, thanks to new technology.",
             "Artificial intelligence will also change how cities are managed. Traffic lights will adjust automatically depending on traffic, and sensors will monitor air quality in real time. However, experts warn that unless cities plan carefully, this new technology could increase inequality between wealthy and poorer neighbourhoods.",
             "One of the biggest challenges will be green spaces. As cities grow, unless local governments protect parks and forests, urban areas may lose the natural spaces that keep the air clean and improve people's wellbeing. Many architects are already designing buildings covered in plants to help solve this problem.", head='The Cities of the Future')
sheet(P + '04-reading-future-cities', *MOD, 'Reading', 'The Cities of the Future', 4,
      'Read the article about future cities. Notice how it uses <strong>will, may, could</strong> and conditionals to talk about the future.', [
    mcq('Choose the correct answer', 'Circle A, B or C.', [
        ('What will most buildings run on, according to the text?', ['Coal', 'Solar and wind power', 'Petrol'], 1), ('What will AI help manage in cities?', ['Traffic lights and air quality', 'School timetables', 'House prices'], 0),
        ('What is one risk mentioned about new technology?', ['It could increase inequality', 'It will be too expensive for everyone', "It won't work"], 0), ('What are architects doing to help green spaces?', ['Building fewer houses', 'Designing buildings covered in plants', 'Removing all parks'], 1)], cols=1, stage='Understanding'),
    tf('True, False or Doesn\'t say?', None, [
        ('All experts agree cities will improve in every way.', False, 'the text warns of risks'), ('Electric vehicles will probably replace most petrol cars.', True, None), ('Sensors will monitor air quality.', True, None),
        ('Public transport will be free.', False, "doesn't say — the text says it will be faster"), ('Many architects are already designing green buildings.', True, None)]),
    rewrite('Find the conditional', 'Find and copy one first-conditional sentence from the text (with <i>if</i> or <i>unless</i>).', [
        ('Your example:', 'e.g. If governments invest enough in renewable energy, most buildings will run entirely on solar and wind power.')], arrow=' ', stage='Using the language'),
    match('Words in context', 'Draw a line from each word to its meaning.', [
        ('inequality', 'a lack of fairness between groups'), ('wealthy', 'rich'), ('wellbeing', 'health and happiness'), ('adjust', 'change to fit a situation'), ('monitor', 'watch and check regularly')]),
    fill('Complete the sentences', 'Use the correct form of the verb.', [
        'If governments [invest] (invest) in solar power, buildings [will use] (use) clean energy.', 'Unless cities [plan] (plan) carefully, inequality [could grow] (grow).', 'As soon as electric cars [become] (become) cheaper, more people [will buy] (buy) them.'], long=True),
    rewrite('Your opinion', 'Answer in a full sentence.', [
        ('Which prediction in the text do you find most likely?', 'I think electric vehicles will replace petrol cars.'), ('Which prediction worries you most?', 'The risk of inequality worries me most.'), ('How will your city change in 30 years?', 'It will probably have more green spaces and fewer cars.')], arrow=' →<br>'),
    cloze('Summary', 'Complete the summary with words from the box.', [
        'Experts [predict] that cities will be very [different] in 30 years. Buildings will use [solar] and wind power, and [artificial] intelligence will manage [traffic]. However, [unless] cities plan carefully, there could be more [inequality].'], bank='predict · different · solar · artificial · traffic · unless · inequality'),
    write('Your city', 'Write 4–5 sentences predicting how your city will change in 30 years. Use <i>will, may, could</i> and a conditional.', 5,
          "My city will probably have more green spaces. If the council invests in public transport, fewer people will use cars. Electric buses will replace diesel ones. Unless we protect the old centre, tourists may damage it.", 8),
], cando=['I can understand an article about the future.', 'I can find first conditionals in a text.', 'I can write predictions with <i>will, may, could</i>.'], pre=RT)

# ------------------------------------------------------------------ 2.5
TASK = '<div class="reading-text"><p><strong>Task.</strong> You are moving to a new city for a new job. Write an email to an English-speaking friend. In your email, you should:</p><p>• explain why you\'re moving<br>• say how you feel about the change<br>• invite your friend to visit you once you\'ve settled in</p><p>Write your email in about 100 words.</p></div>'
sheet(P + '05-writing-pet-email', *MOD, 'Writing', 'A PET-style Email', 5,
      'Today you write an email in the style of the Cambridge PET (B1 Preliminary). <strong>Cover all three points</strong> and write about 100 words.', [
    match('Useful language', 'Draw a line from each function to its phrase.', [
        ('Explaining a decision', "I've decided to move because…"), ('Expressing mixed feelings', "I'm a bit nervous, but also excited."), ('Inviting someone', "Why don't you come and stay for a weekend?"), ('Opening', 'I hope you are well.'), ('Closing', 'Write soon and tell me your news!')], stage='Warm-up'),
    fill('Complete the phrases', 'Complete each phrase with one word.', [
        'I\'ve [decided] to move because I got a new job.', 'I\'m a [bit] nervous, but I\'m also really excited.', 'It would be [great] if you could visit me.', 'As soon as I\'ve [settled] in, I\'ll send you my address.', 'You can [stay] with me for a weekend.', 'I\'m really [looking] forward to seeing you.'], cols=1),
    circle('Choose the best option', None, [
        '{I\'ve decided to move*|I decided to moving} because of work.', "If you {come*|will come} in June, we'll go to the beach.", "I'm {looking forward to seeing*|looking forward to see} you.", "I'll write as soon as I {arrive*|will arrive}.", 'It {would be*|will being} great if you could come.'], stage='Practice'),
    rewrite('Develop the point', 'Add a reason or a detail to each sentence.', [
        ("I'm moving to Valencia.", "I'm moving to Valencia because I've got a new job in a design studio."), ("I'm nervous.", "I'm a bit nervous because I don't know anyone there."), ("Come and visit me.", "Come and visit me in the summer — we can go to the beach.")], arrow=' →<br>'),
    cloze('Model email', 'Complete the model email with words from the box.', [
        'Hi Sam, How are you? I\'ve got some big news: I\'m [moving] to Valencia next month because I\'ve [got] a new job in a design studio. I\'m a bit [nervous] because I don\'t know anyone there, but I\'m also really [excited]. As soon as I\'ve [settled] in, why don\'t you come and [stay] for a weekend? We can go to the beach! Write [soon]. Anna'],
          bank='moving · got · nervous · excited · settled · stay · soon', stage='Challenge'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('I am agree with the change.', 'I agree with the change.'), ('I wanted to tell you that I move to Valencia.', "I wanted to tell you that I'm moving to Valencia."), ('I hope that you come to visit me.', 'I hope you can come to visit me.'),
        ('Kisses and hugs.', 'Best wishes / Love, Anna'), ('I will tell you when I will arrive.', 'I will tell you when I arrive.'), ('I am very exciting.', 'I am very excited.')], tip=TRAPS + '<i>excited / nervous</i> (feelings) vs <i>exciting / boring</i> (things). In emails use <i>Love, / Best wishes,</i>.'),
    grid('Plan your email', 'Complete your plan (words, not sentences).', ['Point', 'Your ideas'], [
        ['Why are you moving?', ''], ['How do you feel?', ''], ['Invitation: when and what to do?', ''], ['Greeting and closing', ''], ['One extra detail', '']], 'Personal answers.', 5),
    write('Write your email', 'Write your email for the task above. Cover all three points, in about 100 words.', 10,
          "Hi Sam, How are you? I've got some big news: I'm moving to Valencia next month because I've got a new job in a design studio. I'm a bit nervous because I don't know anyone there, but I'm also really excited. It's a great opportunity for my career. As soon as I've settled in, why don't you come and stay for a weekend? We can go to the beach and try the local food! I hope you can come. Write soon! Anna", 12),
], cando=['I can read a task and cover every point.', 'I can express mixed feelings.', 'I can write an email of about 100 words.'],
      checklist=['I covered the three points of the task.', 'I used a greeting and a closing.', 'I expressed mixed feelings (<i>nervous but excited</i>).', 'I used a first conditional or time clause (<i>As soon as…</i>).', 'I wrote about 100 words and checked spelling.'], pre=TASK)

# ------------------------------------------------------------------ 2.6
sheet(P + '06-review-module-2', *MOD, 'General Review', 'Module 2 Review — Futures &amp; Real Conditions', 6,
      'This is the review of Module 2. It uses only lessons 2.1–2.5: future forms, first conditional, time clauses, environment and technology.', [
    cloze('Grammar cloze', 'Complete with the correct future form, first conditional or time-clause tense.', [
        'If we [don\'t reduce] (not / reduce) plastic waste, the oceans [will get] (get) worse every year. As soon as I [get] (get) home, I [will recycle] (recycle) all this packaging. Unless companies [change] (change) their habits, pollution [will continue] (continue) to rise. Look at that traffic — it [is going to be] (be) terrible today! I think public transport [will improve] (improve) a lot in the next ten years.'], stage='Grammar'),
    circle('Circle the correct form', None, [
        'If it {rains*|will rain}, we\'ll stay at home.', "I'll call you when I {arrive*|will arrive}.", "{Unless you hurry*|Unless you don't hurry}, you'll miss the train.", "We {are meeting*|will meet} at six — I've booked a table.", "After she {finishes*|will finish}, she'll leave.", 'I think it {will*|is going to} be sunny next week (prediction).']),
    match('Vocabulary: environment and technology', 'Draw a line from each word to its meaning.', [
        ('renewable energy', 'Power from sun, wind, etc.'), ('deforestation', 'Cutting down forests.'), ('device', 'A small electronic gadget.'), ('artificial intelligence', 'Technology that can "think" and learn.'), ('recycle', 'Use materials again.'), ('pollution', 'Dirty air, water or land.')], stage='Vocabulary'),
    mcq('Mini-reading', 'Read the text. Circle A, B or C.', [
        ('What could happen if more people install smart devices?', ['Homes will use more energy', 'Homes will use less energy', 'Nothing will change'], 1), ('What is stopping many families from using this technology now?', ['The price', 'The size', 'The colour'], 0),
        ('When will most new houses include it as standard?', ['As soon as it becomes cheaper', 'Never', 'Next year'], 0)], cols=1, stage='Reading and writing',
        pre=reading("If more people install smart devices, homes will use much less energy. Unless the price of this technology falls, though, many families won't be able to afford it. As soon as it becomes cheaper, experts predict most new houses will include it as standard.", head='Smart homes')),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('If it will rain, we will stay at home.', 'If it rains, we will stay at home.'), ("I'll call you when I will arrive.", "I'll call you when I arrive."), ("Unless you don't hurry, you'll be late.", "Unless you hurry, you'll be late."),
        ('The contamination is a big problem.', 'Pollution is a big problem.'), ('The technology is changing fast.', 'Technology is changing fast.'), ('I will tell you before I will leave.', 'I will tell you before I leave.')]),
    order('Order the words', None, [
        ('If / we / recycle / the / planet / will / be / cleaner', 'If we recycle, the planet will be cleaner.'), ("you / Unless / hurry, / miss / the / will / you / bus", "Unless you hurry, you will miss the bus."), ('as / call / I / I / arrive / will / you / soon / as', 'I will call you as soon as I arrive.'),
        ('will / What / if / happen / rains / it / ?', 'What will happen if it rains?'), ('until / wait / I / come / will / you / back', 'I will wait until you come back.')]),
    write('Predictions', 'Write 3–4 sentences with your predictions about technology in 10 years. Use <i>will</i> and the first conditional.', 5,
          "I think most cars will be electric in 10 years. If public transport improves, fewer people will need their own car. As soon as batteries become cheaper, electric vehicles will be available to everyone.", 8),
], cando=['I can use future forms, first conditional and time clauses.', 'I can use environment and technology vocabulary.', 'I can write predictions and an email about plans.'])
