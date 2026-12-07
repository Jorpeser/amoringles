import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../../scripts'))
from ws import *

I = "The exercises get harder step by step. Do them <strong>without</strong> looking at the lesson, then check the answer key and write your score in each box."
MOD = ('B1', 3, 'Hypothesis &amp; Advice')
P = 'b1/m3/'
TRAPS = '<strong>Watch out!</strong> '

# ------------------------------------------------------------------ 3.1
sheet(P + '01-grammar-second-conditional', *MOD, 'Grammar', 'Second Conditional', 1, I, [
    fill('Complete the second conditional', 'Use <i>if + past simple, would + base verb</i>.', [
        'If I [won] (win) the lottery, I [would travel] (travel) around the world.', 'She [would be] (be) less stressed if she [had] (have) more free time.', 'If they [lived] (live) closer, we [would see] (see) each other more often.',
        'What [would] you [do] (do) if you [lost] (lose) your job?', 'If I [were] (be) you, I [would take] (take) the job.', 'He [wouldn\'t be] (not / be) so tired if he [slept] (sleep) more.'], long=True, stage='Warm-up',
         tip='<strong>Second conditional</strong> = unreal or unlikely situations in the present/future: <i>If I won the lottery, I would travel.</i> With <i>be</i> we use <strong>were</strong> for all persons: <i>If I were you…</i>'),
    circle('Real or hypothetical?', 'First conditional (real / likely) or second conditional (hypothetical / unlikely)? Choose the correct sentence.', [
        '{If it rains tomorrow, I\'ll take an umbrella.*|If it rained tomorrow, I would take an umbrella.} (likely)', '{If I am the president, I will change education.|If I were the president, I would change education.*} (hypothetical)',
        '{If she studies harder, she will pass next week.*|If she studied harder, she would pass next week.} (likely)', '{If I had wings, I will fly.|If I had wings, I would fly.*} (impossible)', "{If you don't hurry, you'll miss the train.*|If you didn't hurry, you would miss the train.} (real)"], stage='Practice'),
    match('Conditions and results', 'Draw a line from each condition to the best result.', [
        ('If I had a million euros,', "I'd buy a house by the sea."), ('If I lived in the countryside,', "I'd have a dog."), ('If she spoke Chinese,', "she'd work in Beijing."), ("If we didn't have exams,", "we'd travel more."),
        ('If he were taller,', "he'd play basketball.")]),
    rewrite('Correct the mistake', 'Each sentence has one mistake. Write the correct sentence.', [
        ('If I would have more money, I would buy a house.', 'If I had more money, I would buy a house.'), ('If she was you, she will accept the offer.', 'If she were you, she would accept the offer.'),
        ('If I will win, I would go to Paris.', 'If I won, I would go to Paris.'), ("What do you do if you won the lottery?", 'What would you do if you won the lottery?'), ('If he would study, he would pass.', 'If he studied, he would pass.')], arrow=' →<br>'),
    rewrite('Make it hypothetical', 'Change each sentence to the second conditional.', [
        ("I don't have a car, so I can't drive to work.", 'If I had a car, I could drive to work.'), ("She isn't tall, so she doesn't play basketball.", 'If she were tall, she would play basketball.'),
        ("We don't live near the sea, so we don't go swimming.", 'If we lived near the sea, we would go swimming.'), ("He works too much, so he is tired.", "If he didn't work so much, he wouldn't be tired."),
        ("I don't speak French, so I can't live in Paris.", 'If I spoke French, I could live in Paris.')], arrow=' →<br>', stage='Challenge'),
    order('Order the words', None, [
        ('I / were / If / you / I / would / apologise', 'If I were you, I would apologise.'), ('you / would / What / do / if / lost / you / your / keys / ?', 'What would you do if you lost your keys?'), ('more / If / money / we / had / would / travel / we', 'If we had more money, we would travel.'),
        ('could / If / fly / I / would / I / visit / Japan', 'If I could fly, I would visit Japan.'), ('wouldn\'t / She / tired / so / she / slept / if / more / be', "She wouldn't be so tired if she slept more.")]),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('If I would be rich, I would buy a boat.', 'If I were rich, I would buy a boat.'), ('If I have more time, I would learn Chinese. (unlikely)', 'If I had more time, I would learn Chinese.'), ('If I was you, I will go.', 'If I were you, I would go.'),
        ("What would you to do?", 'What would you do?'), ("I wouldn't to tell him.", "I wouldn't tell him."), ('If I will had time, I help you.', 'If I had time, I would help you.')],
            tip=TRAPS + 'Spanish uses the imperfect subjunctive (<i>si tuviera…, haría…</i>). In English: <strong>if + past simple</strong>, <strong>would + infinitive</strong>. Never <i>would</i> after <i>if</i>.'),
    write('What would you do?', 'Answer these hypothetical questions in full sentences (second conditional).', 4,
          "If I found a wallet with money in the street, I would take it to the police. If I could live anywhere in the world, I would live in New Zealand. If I won a lot of money, I would give some to my family. I wouldn't stop studying.", 8),
], cando=['I can make second-conditional sentences.', 'I can choose between first and second conditional.', 'I can say <i>If I were you…</i> to give advice.'])

# ------------------------------------------------------------------ 3.2
sheet(P + '02-grammar-modals-deduction', *MOD, 'Grammar', 'Modals of Deduction &amp; Probability', 2, I, [
    circle('Choose the best modal', 'Circle the modal that matches the certainty shown.', [
        'All the lights are off and no one is answering — they {might|must*} be out.', "She's not answering her phone. She {must*|can't} be busy.", "He's worn that ring on his left hand for years — he {might|must*} be married.",
        "That story {can't*|might} be true — it's completely impossible.", "I'm not sure, but it {might*|must} rain later.", 'It {must|can\'t*} be Tom — he is in Paris this week.'], stage='Warm-up',
           tip='<strong>must</strong> = almost sure (yes). <strong>can\'t</strong> = almost sure (no). <strong>might / may / could</strong> = possible (50%).'),
    fill('Complete with a modal', 'Use <i>must, might, could</i> or <i>can\'t</i>.', [
        'The neighbours\' car isn\'t there. They [must] have gone out.', 'You\'ve been studying all week — you [must] be exhausted.', 'I\'m not sure who\'s at the door — it [might] be Mia, or it [could] be a neighbour.',
        'He said he was in Rome yesterday, but I saw him here — he [can\'t] be telling the truth.', 'The shop is dark: it [must] be closed.', 'She [can\'t] be a doctor — she is only fifteen!'], long=True),
    match('Clue → deduction', 'Draw a line from each clue to the best deduction.', [
        ('The ground is wet but the sky is clear.', 'It must have rained.'), ('Your friend is yawning all the time.', 'He must be tired.'), ('The shop light is on but nobody answers.', 'Someone might be inside.'),
        ('She has no coat and it is snowing.', "She can't be going far."), ('He speaks Spanish perfectly.', 'He must have lived in Spain.')], stage='Practice'),
    rewrite('Make a deduction', 'Write a deduction for each situation. Use <i>must, might</i> or <i>can\'t</i>.', [
        ("Your teacher isn't in class. You see her bag.", "She must be here. / She might be in the staff room."), ("Your friend has a big smile and a new ring.", 'He must be engaged.'),
        ('The phone rings. It is 3 am.', "It can't be good news. / It might be a wrong number."), ('A man is wearing a uniform and carrying a stethoscope.', 'He must be a doctor.'), ('The car is in the garage, but nobody answers the door.', 'They might be asleep.')], arrow=' →<br>'),
    dialog('Mystery', 'Complete the dialogue with <i>must, might</i> or <i>can\'t</i>.', [
        ('Eva', 'Someone has eaten my cake! It [must] have been Leo.'), ('Ana', 'It [can\'t] have been Leo — he is on holiday.'), ('Eva', 'Then it [might] have been your brother.'), ('Ana', 'Maybe. He [must] be hungry all the time!')], stage='Challenge'),
    order('Order the words', None, [
        ('be / must / She / tired', 'She must be tired.'), ("can't / He / telling / be / the / truth", "He can't be telling the truth."), ('might / It / true / be', 'It might be true.'), ('must / have / gone / They / out', 'They must have gone out.'),
        ('be / She / might / lost', 'She might be lost.')]),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('It must to be Tom.', 'It must be Tom.'), ("It doesn't must be true.", "It can't be true."), ('He may to be at home.', 'He may be at home.'), ('She must is tired.', 'She must be tired.'), ('Maybe it can be Anna.', 'It could be Anna.'),
        ('It is impossible that he is rich.', "He can't be rich.")], tip=TRAPS + 'For deductions the negative of <i>must</i> is <strong>can\'t</strong> (not <i>mustn\'t</i>). Modals have no <i>to</i> and no <i>-s</i>. <i>Puede que</i> = <i>might / may</i>.'),
    write('Mystery situation', 'Write 3 deductions about a mystery situation of your choice (use <i>must, might, can\'t</i>).', 3,
          "The door is open and the lights are on. Someone must be at home. It can't be my parents because they are on holiday, so it might be my brother. Or it could be a thief!", 8),
], cando=['I can make deductions with <i>must, might, can\'t</i>.', 'I can show how sure I am.', 'I can describe a mystery situation.'])

# ------------------------------------------------------------------ 3.3
sheet(P + '03-vocabulary-dilemmas-advice', *MOD, 'Vocabulary', 'Dilemmas &amp; Advice', 3, I, [
    match('Expression and meaning', 'Draw a line from each expression to its meaning.', [
        ('face a dilemma', 'To have a difficult decision to make.'), ('weigh up the pros and cons', 'To think carefully about the advantages and disadvantages.'), ('on balance', 'Considering everything, in the end.'), ('make up your mind', 'To decide something finally.'),
        ('sleep on it', 'To wait until tomorrow to decide.'), ('take a risk', 'To do something that might have a bad result.')], stage='Warm-up'),
    fill('Advice expressions', 'Complete each advice expression with one word.', [
        'If I [were] you, I\'d think about it carefully.', '[In] your place, I would ask for help.', 'My advice [to] you would be to wait a bit longer.', 'Why [don\'t] you talk to him?', 'I\'d [suggest] talking to your teacher.', 'You\'d [better] not decide today.'], long=True),
    match('Dilemma and advice', 'Draw a line from each dilemma to the best advice.', [
        ("\"I don't know whether to accept the job offer.\"", "Think about the salary, but also your happiness at work."), ("\"I can't decide if I should tell my friend the truth.\"", 'Being honest is usually the best option, even if it\'s hard.'),
        ("\"I'm not sure if I should move abroad.\"", "Weigh up how much you'd miss your family and friends."), ('"I want to quit my job but I have no savings."', 'Save some money first, then decide.')], stage='Practice'),
    wordsearch('Decision word search', 'Find the words in the grid.', ['dilemma', 'advice', 'decide', 'choice', 'regret', 'doubt', 'option', 'balance'], size=12),
    cross('Dilemma crossword', 'Complete the crossword.', [('DILEMMA', 0, 0, 'A'), ('DECIDE', 0, 0, 'D'), ('LISTEN', 0, 2, 'D'), ('MISTAKE', 0, 4, 'D'), ('ADVICE', 0, 6, 'D')],
          {'DILEMMA': 'A situation with a difficult choice.', 'DECIDE': 'To choose after thinking.', 'LISTEN': 'To pay attention to what someone says.', 'MISTAKE': 'Something you do wrong.', 'ADVICE': 'A suggestion about what to do.'}, stage='Challenge'),
    circle('Odd one out', None, [
        '{advise|suggest|recommend|ignore*}', '{dilemma|problem|difficulty|solution*}', '{regret|doubt|hesitate|decide*}', '{pros|advantages|benefits|cons*}', '{in your place|if I were you|my advice is|by the way*}'], sep=' — '),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('I took a decision.', 'I made a decision.'), ('My advice is that you to wait.', 'My advice is to wait / that you wait.'), ('He gave me a good advice.', 'He gave me some good advice.'), ('I have a doubt about the job.', "I'm not sure about the job. / I have doubts about the job."),
        ('In your place, I would to go.', 'In your place, I would go.'), ('I am agree with you.', 'I agree with you.')], tip=TRAPS + '<i>advice</i> is uncountable (<i>some advice, a piece of advice</i>). <i>Make</i> a decision / a mistake (not <i>take</i> or <i>do</i>).'),
    write('Your own dilemma', 'Describe a real or imaginary dilemma and what you would do. Use at least one expression from Exercise 1.', 5,
          "I'm facing a dilemma: I've got two job offers. One pays more, but the other is closer to my family. I'm weighing up the pros and cons. On balance, I think I'd choose the second because I'd be happier. If I were you, I'd sleep on it too.", 8),
], cando=['I can use expressions for dilemmas and decisions.', 'I can give advice with <i>If I were you…</i>', 'I can describe a dilemma and what I would do.'])

# ------------------------------------------------------------------ 3.4
RT = reading("Should schools ban mobile phones completely? It's a question that divides parents, teachers, and students alike.",
             "On one hand, phones can be a huge distraction in class — many teachers say students would concentrate much better if phones weren't allowed at all. Some schools that have already banned phones report improvements in students' grades and social interaction during breaks.",
             "On the other hand, some argue that a complete ban isn't realistic in today's world. Phones can be useful for research, and in an emergency, parents want to be able to reach their children immediately. If schools banned phones entirely, some students might feel less safe, and others believe it wouldn't teach young people how to use technology responsibly — a skill they'll need as adults.",
             "On balance, a middle-ground policy — allowing phones only at certain times, like breaks — could weigh up the benefits of both sides more fairly than a total ban. Whatever schools decide, this debate isn't likely to go away soon.", head='Should Schools Ban Phones?')
sheet(P + '04-reading-opinion-text', *MOD, 'Reading', 'Should Schools Ban Phones?', 4,
      'Read the opinion text. Notice how the writer presents <strong>both sides</strong> before giving a conclusion.', [
    mcq('Choose the correct answer', 'Circle A, B or C.', [
        ('What do some teachers believe about banning phones?', ['Students would concentrate better', 'Grades would get worse', "It's not important"], 0), ('Why do some parents want phones allowed?', ['So students can play games', 'So they can reach their children in an emergency', "So students don't get bored"], 1),
        ('What does the writer suggest as a possible compromise?', ['Banning phones completely', 'Allowing phones only at certain times', 'Giving every student a phone'], 1)], cols=1, stage='Understanding'),
    tf('True, False or Doesn\'t say?', None, [
        ('Everyone agrees about phones in schools.', False, 'it divides people'), ('Some schools that banned phones report better grades.', True, None), ('Phones can be useful for research.', True, None),
        ('Most students want a total ban.', False, "doesn't say"), ('The writer prefers a middle-ground policy.', True, None)]),
    rewrite('Find the argument', 'Find one argument FOR banning phones and one AGAINST, and copy the sentence.', [
        ('For:', 'e.g. many teachers say students would concentrate much better if phones weren\'t allowed at all.'), ('Against:', 'e.g. Phones can be useful for research. / parents want to be able to reach their children immediately.')], arrow=' ', stage='Using the language'),
    match('Words and phrases', 'Draw a line from each word or phrase to its meaning.', [
        ('divide', 'split people into different opinions'), ('distraction', 'something that takes attention away'), ('on balance', 'considering everything'), ('realistic', 'possible in real life'), ('middle-ground', 'a compromise')]),
    fill('Second conditional in the text', 'Complete with the correct form.', [
        'If schools [banned] (ban) phones entirely, some students [might feel] (feel) less safe.', 'Students [would concentrate] (concentrate) much better if phones [weren\'t] (not / be) allowed.', 'It [wouldn\'t teach] (not / teach) young people how to use technology responsibly.'], long=True),
    rewrite('The writer\'s opinion', 'Does the writer support a total ban, no ban at all, or a middle-ground approach? Explain with evidence.', [
        ('Your answer:', 'A middle-ground approach: "a middle-ground policy — allowing phones only at certain times, like breaks — could weigh up the benefits of both sides more fairly than a total ban."')], arrow=' ', ),
    rewrite('Your opinion', 'Answer in a full sentence.', [
        ('Do you think phones should be banned in schools? Why?', 'I think they should be allowed only at breaks because they distract students in class.'), ('What would you do if you were a headteacher?', 'If I were a headteacher, I would let students use phones only for research.')], arrow=' →<br>'),
    write('Your view', 'Write 4–5 sentences giving your view. Use <i>In my opinion, On the other hand, On balance</i> and a conditional.', 5,
          "In my opinion, phones should not be banned completely. On the one hand, they distract students in class. On the other hand, they are useful for research. If schools allowed phones only at certain times, everyone would be happier. On balance, a middle-ground policy is best.", 8),
], cando=['I can understand an opinion text.', 'I can identify arguments for and against.', 'I can give my opinion with conditionals.'], pre=RT)

# ------------------------------------------------------------------ 3.5
MODEL = '<div class="reading-text"><p><strong>Should students wear school uniforms?</strong><br><u>In my opinion</u>, uniforms have real benefits. <u>For example</u>, they reduce pressure to wear expensive clothes and help students focus on learning instead of appearance. <u>On the other hand</u>, some students feel uniforms limit their individuality and self-expression. <u>On balance</u>, I believe the advantages outweigh the disadvantages, especially for younger students.</p></div>'
sheet(P + '05-writing-opinion-article', *MOD, 'Writing', 'A Short Opinion Article', 5,
      'Today you write a short opinion article (about 100 words). Read the model and study its three parts: <strong>introduction, arguments, conclusion</strong>.', [
    match('Structure', 'Draw a line from each part of the article to its function.', [
        ('Introduction', 'introduce the topic and give your opinion'), ('Arguments', '2–3 points with examples'), ('Conclusion', 'your final opinion'), ('Connectors', 'link your ideas')], stage='Warm-up'),
    fill('Connectors of opinion', 'Complete with <i>In my opinion, On the other hand, For example, On balance</i>.', [
        '[In my opinion], I think social media has more disadvantages than advantages.', '[For example], many people use it to stay in touch with family abroad.', '[On the other hand], it can also be very addictive.', '[On balance], I believe it should be used carefully and in moderation.'], long=True),
    circle('Choose the best connector', None, [
        '{In my opinion*|At first}, uniforms are a good idea.', 'Uniforms are cheap. {However*|For example}, some students dislike them.', 'Many schools use them. {For example*|On balance}, in the UK they are very common.', '{On balance*|For example}, I think uniforms are a good idea.', 'They save time. {In addition*|However}, they look smart.'], stage='Practice'),
    rewrite('Give an example', 'Add an example to each statement (use <i>For example</i>).', [
        ('Social media has advantages.', 'Social media has advantages. For example, you can stay in touch with friends abroad.'), ('Exercise is good for you.', 'Exercise is good for you. For example, it reduces stress.'), ('Homework can be useful.', 'Homework can be useful. For example, it helps you remember the lesson.')], arrow=' →<br>'),
    cloze('Complete the article', 'Complete the article with words from the box.', [
        'Should students do homework? [In] my opinion, a little homework is useful. [For] example, it helps students remember the lesson. [On] the other hand, too much homework can be stressful. [On] balance, I believe teachers should give short, interesting tasks.'],
          bank='In · For · On · On', stage='Challenge'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('In my opinion, I think that is good.', 'In my opinion, it is good. / I think it is good.'), ('At my opinion, uniforms are good.', 'In my opinion, uniforms are good.'), ('By one hand… by the other hand…', 'On the one hand… on the other hand…'),
        ('I am agree with uniforms.', 'I agree with uniforms.'), ('Also, they are cheap.', 'In addition, they are cheap.'), ('At the end, I am in favour of uniforms.', 'In the end / On balance, I am in favour of uniforms.')]),
    grid('Plan your article', 'Complete your plan (words, not sentences).', ['Part', 'Your ideas'], [
        ['Topic and your opinion', ''], ['Argument 1 + example', ''], ['Argument 2 (the other side)', ''], ['Conclusion', ''], ['Connectors to use', '']], 'Personal answers.', 5),
    write('Write your article', 'Write a short opinion article (about 100 words) about a topic that divides opinion (e.g. <i>Should students wear school uniforms?</i>). Include an introduction, two arguments and a conclusion.', 10,
          "Should students wear school uniforms? In my opinion, uniforms have real benefits. For example, they reduce pressure to wear expensive clothes and help students focus on learning instead of appearance. On the other hand, some students feel uniforms limit their individuality and self-expression. If students could choose their clothes, they would feel more comfortable. On balance, I believe the advantages outweigh the disadvantages, especially for younger students.", 12),
], cando=['I can structure an opinion article.', 'I can use connectors of opinion.', 'I can give arguments and examples.'],
      checklist=['I included an introduction, arguments and a conclusion.', 'I used at least two opinion connectors.', 'I gave an example for my argument.', 'I used a conditional (<i>would</i>) at least once.', 'My article is about 100 words and I checked spelling.'], pre=MODEL)

# ------------------------------------------------------------------ 3.6
sheet(P + '06-review-module-3', *MOD, 'General Review', 'Module 3 Review — Hypothesis &amp; Advice', 6,
      'This is the review of Module 3. It uses only lessons 3.1–3.5: second conditional, modals of deduction, dilemmas and advice, opinion writing.', [
    cloze('Grammar cloze', 'Complete with the second conditional or a modal of deduction (<i>might / must / can\'t</i>).', [
        'If I [had] (have) more time, I [would learn] (learn) a new language. She\'s not answering — she [must] be asleep, it\'s very late. If you [were] (be) me, what [would] you [do] (do)? He said he was at home all night, but a neighbour saw him out — he [can\'t] be telling the truth.'], stage='Grammar'),
    circle('Circle the correct form', None, [
        'If I {had*|would have} more money, I would buy a house.', 'She {must*|can\'t} be tired — she has been working for 14 hours.', "If I {am|were*} you, I'd accept the offer.", "It {can't*|might} be true — it's impossible!", 'What {will|would*} you do if you won?', "He {might*|must} be at home, but I'm not sure."]),
    match('Vocabulary: dilemmas and advice', 'Draw a line from each expression to its meaning.', [
        ('weigh up', 'To consider the pros and cons.'), ('on balance', 'Considering everything.'), ('face a dilemma', 'To have a hard decision.'), ('make up your mind', 'To decide finally.'), ('sleep on it', 'To wait until tomorrow to decide.'), ('regret', 'To feel sorry about something you did.')], stage='Vocabulary'),
    mcq('Mini-reading', 'Read the text. Circle A, B or C.', [
        ("What is Sara's dilemma about?", ['Choosing a university', 'Staying home or moving abroad', 'Buying a house'], 1), ('What does Sara think, on balance?', ['She should stay home', 'The opportunity might be worth it', "She can't decide at all"], 1)], cols=1, stage='Reading and writing',
        pre=reading("Sara is facing a dilemma: stay in her hometown near family, or move abroad for a better job. On balance, she thinks the opportunity abroad might change her life for the better, even though it means being far from loved ones.", head='A tough call')),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('If I would be rich, I would buy a boat.', 'If I were rich, I would buy a boat.'), ("It doesn't must be true.", "It can't be true."), ('He gave me a good advice.', 'He gave me some good advice.'), ('I took a decision.', 'I made a decision.'),
        ('If I was you, I will go.', 'If I were you, I would go.'), ('It must to be Tom.', 'It must be Tom.')]),
    order('Order the words', None, [
        ('If / were / I / you, / I / would / apologise', 'If I were you, I would apologise.'), ('be / must / She / tired', 'She must be tired.'), ("can't / He / true / be / telling / the / truth", "He can't be telling the truth."),
        ('would / What / do / you / ?', 'What would you do?'), ('weigh / Let\'s / the / up / pros / and / cons', "Let's weigh up the pros and cons.")]),
    write('Give advice', 'Write 3–4 sentences giving advice to someone facing a difficult decision, using the second conditional.', 5,
          "If I were you, I'd make a list of the pros and cons first. If you weighed up both options carefully, you'd probably feel more confident about your decision. I'd also talk to people who've faced a similar dilemma.", 8),
], cando=['I can use the second conditional and modals of deduction.', 'I can use dilemma and advice vocabulary.', 'I can write an opinion text and give advice.'])
