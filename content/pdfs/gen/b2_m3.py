import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../../scripts'))
from ws import *

I = "The exercises get harder step by step. Work through them in order, using only what you have learned in the lesson."
MOD = ('B2', 3, 'Full Conditionals')
P = 'b2/m3/'
TRAPS = '<strong>Watch out!</strong> '
KWR = 'Rewrite the sentence so that it has a similar meaning to the first one. Use the word in capitals. Do not change the word.'
KW = 'Complete the second sentence so that it has a similar meaning to the first. Use the word given. Do not change the word. Use between two and five words, including the word.'

# ------------------------------------------------------------------ 3.1
sheet(P + '01-grammar-third-conditional', *MOD, 'Grammar', 'Third Conditional', 1, I, [
    fill('Complete the third conditional', 'Use <i>if + past perfect, would have + past participle</i>.', [
        'If I [had known] (know) about the traffic, I [would have left] (leave) earlier.', 'She [would have passed] (pass) the exam if she [had studied] (study) harder.', 'If they [hadn\'t missed] (not / miss) the flight, they [would have arrived] (arrive) on time.',
        'We [wouldn\'t have got] (not / get) lost if we [had brought] (bring) a map.', 'If he [had listened] (listen), he [would have understood] (understand).', 'What [would] you [have done] (do) if you [had lost] (lose) your passport?'], long=True, stage='Warm-up',
         tip='<strong>Third conditional</strong> = imaginary past: <i>if + past perfect, would (not) have + past participle</i>. It expresses regret, criticism or relief about the past.'),
    rewrite('Rewrite as third conditional', 'Rewrite each real past situation as a hypothetical third conditional.', [
        ("I didn't call you because I lost my phone.", "If I hadn't lost my phone, I would have called you."), ('She was late because she missed the bus.', "If she hadn't missed the bus, she wouldn't have been late."), ("We didn't win because we didn't practise enough.", 'If we had practised enough, we would have won.'),
        ('He got a fine because he parked illegally.', "If he hadn't parked illegally, he wouldn't have got a fine."), ("I didn't go because nobody invited me.", 'If somebody had invited me, I would have gone.')], arrow=' →<br>', stage='Practice'),
    circle('Choose the correct form', None, [
        'If I {would have known|had known*}, I would have told you.', 'She {would have passed*|had passed} if she had studied.', "If we {hadn't left|wouldn't have left*} early, we'd have missed it.".replace('{hadn\'t left|wouldn\'t have left*}','{hadn\'t left*|wouldn\'t have left}'), 'If they {had been*|would have been} more careful, it wouldn\'t have happened.',
        'I {would have gone*|had gone} if you had asked me.', "What would you have done if you {lost|had lost*} your job?"]),
    rewrite('Key-word transformation', KWR, [
        ("I didn't study, so I failed the exam. (HAD)", 'If I had studied, I wouldn\'t have failed the exam.'), ('She missed the flight because she woke up late. (WOULD)', "If she hadn't woken up late, she wouldn't have missed the flight."), ("We didn't buy the house because it was too expensive. (HAD)", 'If it had not been so expensive, we would have bought the house.'),
        ('I regret telling him the secret. (HADN\'T)', "If I hadn't told him the secret…"), ("Without your help, I wouldn't have finished. (IF)", "If you hadn't helped me, I wouldn't have finished.")], arrow=' →<br>', stage='Challenge'),
    rewrite('Error correction', 'Each sentence has one mistake. Rewrite it correctly.', [
        ('If I would have known, I would have told you.', 'If I had known, I would have told you.'), ('If she had studied, she will have passed.', 'If she had studied, she would have passed.'), ("If he hadn't ran, he would have been late.", "If he hadn't run, he would have been late."),
        ('If we would had left earlier, we would have caught it.', 'If we had left earlier, we would have caught it.'), ('I would have go if you had asked.', 'I would have gone if you had asked.')], arrow=' →<br>'),
    cloze('Cloze', 'Complete the text with the correct form of the verbs in brackets.', [
        'Last summer I missed my cousin\'s wedding. If I [had known] (know) the date, I [would have booked] (book) a flight, but nobody told me. If they [had called] (call) me earlier, I [would have been] (be) there. In hindsight, I [should have asked] (should / ask) my aunt.']),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Correct it.', [
        ('If I had known, I would told you.', 'If I had known, I would have told you.'), ("If I would have known, I'd have come.", "If I had known, I'd have come."), ('If she studied more, she would have passed.', 'If she had studied more, she would have passed.'),
        ("I wouldn't have been late if I would have left earlier.", "I wouldn't have been late if I had left earlier."), ('If it would not have rained, we would have gone.', "If it hadn't rained, we would have gone.")], tip=TRAPS + 'Spanish <i>si hubiera sabido, habría venido</i> = English <strong>had known … would have come</strong>. <i>Would</i> never goes in the <i>if</i> clause.'),
    write('Your own third conditionals', 'Write 3 third-conditional sentences about real past situations in your life.', 4, '', 0),
])

# ------------------------------------------------------------------ 3.2
sheet(P + '02-grammar-mixed-conditionals-wish', *MOD, 'Grammar', 'Mixed Conditionals &amp; wish / if only', 2, I, [
    fill('Mixed conditionals', 'A past action affecting a present result: <i>if + past perfect, would + base verb</i>.', [
        'If I [had studied] (study) medicine, I [would be] (be) a doctor now.', 'She [wouldn\'t be] (not / be) so tired now if she [had slept] (sleep) more last night.', 'If we [hadn\'t moved] (not / move) abroad, we [wouldn\'t speak] (not / speak) three languages today.',
        'If he [had taken] (take) that job, he [would live] (live) in Paris now.', 'If you [had told] (tell) me, I [wouldn\'t be] (not / be) so confused.', 'If she [were] (be) braver, she [would have asked] (ask) him earlier.'], long=True, stage='Warm-up',
         tip='<strong>Mixed</strong>: past → present: <i>if + past perfect, would + base</i>. Present → past: <i>if + past simple, would have + pp</i>. <strong>wish / if only</strong> + past simple = present regret; + past perfect = past regret; + would = annoyance/change.'),
    fill('wish or if only?', 'Complete with <i>wish</i> or <i>if only</i> and the correct verb form.', [
        'I [wish] I [had] (have) more free time these days.', '[If only] I [had studied] (study) harder at school — I really regret it now.', 'She [wishes] she [hadn\'t said] (not / say) that yesterday.', 'I [wish] he [would stop] (stop) making that noise — it\'s annoying.',
        '[If only] it [were] (be) the weekend!', 'They [wish] they [had bought] (buy) the house when it was cheap.'], long=True),
    circle('Choose the correct form', None, [
        'I wish I {am|were*} taller.', 'If only I {would have known|had known*} earlier!', 'I wish he {would listen*|listens} to me.', 'If I {had taken*|took} that job, I would be rich now.', "She wishes she {didn't say|hadn't said*} that.", 'If only they {would come|came*} on time!'], stage='Practice'),
    rewrite('Rewrite with wish', 'Rewrite each sentence using <i>wish</i> or <i>if only</i>.', [
        ("I don't have a car.", 'I wish I had a car.'), ("I didn't go to the party.", 'I wish I had gone to the party.'), ('He never listens to me.', 'I wish he would listen to me.'), ("It's raining and I have no umbrella.", 'If only I had an umbrella!'),
        ('She spent all her money.', "She wishes she hadn't spent all her money.")], arrow=' →<br>'),
    rewrite('Key-word transformation', KWR, [
        ("I regret not studying more. (WISH)", 'I wish I had studied more.'), ("He didn't take the job, so he isn't rich now. (TAKEN)", 'If he had taken the job, he would be rich now.'), ("It's a pity I'm not taller. (WISH)", 'I wish I were taller.'),
        ('I would like him to stop shouting. (WOULD)', 'I wish he would stop shouting.')], arrow=' →<br>', stage='Challenge'),
    rewrite('Error correction', 'Each sentence has one mistake. Rewrite it correctly.', [
        ('I wish I am taller.', 'I wish I were taller.'), ('If only I would have known earlier.', 'If only I had known earlier.'), ('She wishes she would have a car.', 'She wishes she had a car.'), ("If I would have studied, I would be a doctor.", 'If I had studied, I would be a doctor.'),
        ('I wish you will come to the party.', 'I wish you would come to the party.')], arrow=' →<br>'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Correct it.', [
        ('I wish to be taller.', 'I wish I were taller.'), ('I wish I would be rich.', 'I wish I were rich.'), ('If I would have more time, I would travel.', 'If I had more time, I would travel.'), ('I regret to not have studied.', "I regret not studying. / I wish I had studied."),
        ('Ojalá I have a car.', 'If only I had a car.')], tip=TRAPS + '<i>Ojalá tuviera</i> = <i>I wish I had / If only I had</i>. After <i>wish</i> we shift one tense back.'),
    write('Regrets and hypotheticals', 'Write 3 sentences: one with <i>wish / if only</i> about a present situation, one about a past regret, and one mixed conditional about how a past decision affects your life now.', 5, '', 0),
])

# ------------------------------------------------------------------ 3.3
sheet(P + '03-vocabulary-regret-hypothesis', *MOD, 'Vocabulary', 'Regret &amp; Hypothesis', 3, I, [
    match('Expression and meaning', 'Draw a line from each expression to its meaning.', [
        ('in hindsight', 'Considering something now, after it has happened.'), ('looking back', 'Reflecting on the past from your current perspective.'), ('what if…?', 'Used to introduce a hypothetical situation.'), ('have second thoughts', "To start doubting a decision you've made."),
        ('turning point', 'A moment when things change significantly.'), ('lesson learned', 'Something useful you understand from a mistake.')], stage='Warm-up'),
    fill('Complete with an expression', 'Use <i>In hindsight, have second thoughts, What if, looking back</i> or <i>turning point</i>.', [
        '[In hindsight], I probably should have accepted that job offer.', 'I\'m starting to [have second thoughts] about moving abroad — it\'s a big change.', '[What if] you had taken a different path in life? Do you ever wonder about that?', '[Looking back], that summer was the happiest time of my life.',
        'Meeting her was the [turning point] in my career.'], long=True),
    circle('Odd one out', None, [
        '{in hindsight|looking back|second thoughts|breakthrough*}', '{regret|remorse|funding*|guilt}', '{what if|suppose|imagine|therefore*}', '{doubt|hesitate|regret|decide*}', '{blame|criticise|forgive*|accuse}'], sep=' — ', stage='Practice'),
    wordsearch('Regret word search', 'Find the words in the grid.', ['regret', 'remorse', 'guilt', 'hindsight', 'doubt', 'blame', 'forgive', 'wonder'], size=13),
    cross('Hindsight crossword', 'Complete the crossword.', [('HINDSIGHT', 0, 0, 'A'), ('HYPOTHETICAL', 0, 0, 'D'), ('NOSTALGIA', 0, 2, 'D'), ('SORROW', 0, 4, 'D'), ('GUILT', 0, 6, 'D'), ('THOUGHT', 0, 8, 'D')],
          {'HINDSIGHT': 'Understanding something after it has happened.', 'HYPOTHETICAL': 'Imagined, not real.', 'NOSTALGIA': 'A longing for the past.', 'SORROW': 'Deep sadness.', 'GUILT': 'The feeling that you did something wrong.', 'THOUGHT': 'An idea in your mind.'}, stage='Challenge'),
    rewrite('Say it with an expression', 'Rewrite each sentence using an expression from this lesson.', [
        ('Now I know I should have accepted the offer.', 'In hindsight, I should have accepted the offer.'), ('I remember my childhood and it was happy.', 'Looking back, my childhood was happy.'), ('Imagine you had said yes.', 'What if you had said yes?'),
        ("I'm not sure about this decision any more.", "I'm having second thoughts about this decision.")], arrow=' →<br>'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Correct it.', [
        ('I regret to have said that.', 'I regret saying that.'), ('I feel me guilty.', 'I feel guilty.'), ('In hindsight I would have studied more.', 'In hindsight, I should have studied more.'), ('I have remorses about it.', 'I feel remorse about it.'),
        ('I am arrepentido.', 'I am sorry / I regret it.')], tip=TRAPS + '<i>regret + -ing</i> (a past action). <i>remorse</i> is uncountable. Spanish <i>arrepentirse</i> = <i>regret</i> / <i>be sorry</i>.'),
    write('A decision you reflect on', 'Using at least two expressions from this lesson, write about a decision you sometimes reflect on (4–5 sentences).', 5, '', 0),
])

# ------------------------------------------------------------------ 3.4
def kwt(title, items, stage=None):
    """items: (first sentence, KEYWORD, second sentence with ........., answer)"""
    return rewrite(title, KW, [(f'{f} <strong>({k})</strong><br>{g}', ans) for f, k, g, ans in items], arrow=' →<br>', stage=stage)

sheet(P + '04-use-of-english-key-word-transformations', *MOD, 'Use of English', 'Key-Word Transformations (FCE Part 4)', 4,
      'This sheet practises <strong>FCE Part 4</strong>. Use the word given — do not change it — and write <strong>between two and five words</strong>, including the word given.', [
    kwt('Part 4 — Set A (conditionals)', [
        ("I didn't study, so I failed the exam.", 'HAD', "If I .......................... , I wouldn't have failed the exam.", 'had studied'), ('I regret not travelling more when I was younger.', 'WISH', 'I .......................... more when I was younger.', 'wish I had travelled'),
        ("Because he didn't leave early, he missed the train.", 'WOULD', 'If he had left early, he .......................... the train.', "wouldn't have missed"), ("Not having a car means she can't visit her parents often now.", 'HAD', 'If she .......................... , she could visit her parents more often now.', 'had a car'),
    ], stage='Warm-up'),
    kwt('Part 4 — Set B (speculation)', [
        ("It's possible that they got lost.", 'HAVE', 'They .......................... lost.', 'might / could have got'), ("I'm certain she didn't know about the meeting.", "CAN'T", 'She .......................... about the meeting.', "can't have known"),
        ("I'm sure he left the keys at home.", 'MUST', 'He .......................... the keys at home.', 'must have left'), ('Perhaps they forgot to call.', 'MIGHT', 'They .......................... to call.', 'might have forgotten'),
    ]),
    kwt('Part 4 — Set C (reporting)', [
        ('Someone told him he should apologise.', 'TOLD', 'He .......................... apologise.', 'was told to'), ('People say the company invented the technology.', 'SAID', 'The company .......................... the technology.', 'is said to have invented'),
        ('"Don\'t touch it," she told me.', 'NOT', 'She told me .......................... it.', 'not to touch'), ('"Where do you live?" he asked me.', 'WHERE', 'He asked me .......................... .', 'where I lived'),
    ], stage='Practice'),
    kwt('Part 4 — Set D (mixed)', [
        ("It's a pity I'm not taller.", 'WISH', 'I .......................... taller.', 'wish I were'), ("He didn't take the job, so he isn't rich now.", 'TAKEN', 'If he .......................... the job, he would be rich now.', 'had taken'),
        ('They say that the old bridge was built in 1920.', 'BELIEVED', 'The old bridge .......................... in 1920.', 'is believed to have been built'), ("I haven't seen her since June.", 'LAST', 'The .......................... her was in June.', 'last time I saw'),
    ]),
    circle('Which structure?', 'Which structure does each sentence need? Choose the best option.', [
        '"I regret telling him." → {I wish I hadn\'t told him*|I wish I didn\'t tell him}', '"It\'s possible that he left." → {He can\'t have left|He might have left*}', '"People say she is rich." → {She is said to be rich*|She says to be rich}', '"It\'s a pity I can\'t swim." → {I wish I could swim*|I wish I would swim}'], cols=1, stage='Challenge'),
    fill('Open cloze', 'Write ONE word for each gap.', [
        'If I [had] known about the traffic, I would [have] left earlier.', 'I wish you [would] stop talking so loudly.', 'She is said [to] be the richest person in town.', 'He must [have] forgotten about the meeting.', 'If only I [had] studied harder!'], long=True),
    fill('Word formation', 'Use the word in capitals to form a word that fits the gap.', [
        'She showed great [wisdom] in her decision. (WISE)', 'He is very [regretful] about what he said. (REGRET)', 'It was an [unforgettable] experience. (FORGET)', 'We had a [disagreement] about the plan. (AGREE)', 'Her [kindness] surprised everyone. (KIND)', 'It is [impossible] to know for sure. (POSSIBLE)'], long=True),
    write('Write your own', 'Write one key-word transformation of your own (first sentence, word in capitals and second sentence).', 3, '', 0),
])

# ------------------------------------------------------------------ 3.5
TASK = '<div class="reading-text"><p><strong>Task.</strong> Write an essay for your English class discussing the following statement:</p><p><em>"Looking back at our lives, most people can identify one decision that changed everything."</em></p><p>Do you agree? Give your opinion, with reasons and examples. Write about 140–190 words.</p></div>'
sheet(P + '05-writing-opinion-essay', *MOD, 'Writing', 'An Opinion Essay About a Past Decision', 5,
      'Today you write an FCE-style opinion essay. Read the task, plan your <strong>opinion, example and counter-argument</strong>, and use <strong>third / mixed conditionals</strong> and <strong>wish / if only</strong> naturally.', [
    match('Useful phrases', 'Draw a line from each phrase to its function.', [
        ('In my opinion…', 'give your view'), ('For instance…', 'give an example'), ('However…', 'introduce a contrast'), ('It could be argued that…', 'mention a counter-argument'), ('To sum up…', 'conclude')], stage='Warm-up'),
    fill('Conditionals in an essay', 'Complete with the correct form of the verb in brackets.', [
        'If I [had not met] (not / meet) my best friend, I [would not have chosen] (not / choose) this career.', 'Many people wish they [had made] (make) different choices.', 'If she [hadn\'t moved] (not / move) abroad, she [would still be] (still / be) living in her hometown.', 'If only we [could] (can) predict the future!'], long=True),
    rewrite('Improve the sentence', 'Rewrite each sentence using the structure in brackets.', [
        ("I took the wrong job and I'm unhappy now. (mixed conditional)", "If I hadn't taken the wrong job, I wouldn't be unhappy now."), ("I didn't study law, so I'm not a lawyer. (mixed conditional)", 'If I had studied law, I would be a lawyer now.'),
        ("I don't speak French. That's a pity. (wish)", 'I wish I spoke French.')], arrow=' →<br>', stage='Practice'),
    circle('Choose the best linker', None, [
        'Some people never regret anything. {However*|Therefore}, most of us do.', '{For instance*|In conclusion}, my move to Madrid changed my career.', '{It could be argued that*|Obviously}, small decisions matter too.', '{To sum up*|Firstly}, one decision can change everything.'], cols=1),
    rewrite('Plan your essay', 'Make notes (words, not sentences).', [
        ('Do you agree with the statement? Why?', ''), ('An example (real or hypothetical) that supports your view', ''), ('A brief counter-argument', ''), ('Your conclusion', '')], arrow=' ', stage='Challenge'),
    rewrite('Language to include', 'Before you write, plan one third / mixed conditional sentence and one wish / if only sentence.', [
        ('Conditional:', ''), ('Wish / if only:', '')], arrow=' '),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Correct it.', [
        ('In my opinion, I think that one decision can change everything.', 'In my opinion, one decision can change everything.'), ('If I would have chosen another job, I would be happier.', 'If I had chosen another job, I would be happier.'), ('At the end, I agree with the statement.', 'In the end / To sum up, I agree with the statement.'),
        ('Looking at the past, I wish I would have studied more.', 'Looking back, I wish I had studied more.')]),
    write('Write your essay', 'Write your essay for the task above (140–190 words).', 14, '', 0),
], pre=TASK)

# ------------------------------------------------------------------ 3.6
sheet(P + '06-review-module-3', *MOD, 'General Review', 'Module 3 Review — Full Conditionals', 6,
      'This is the review of Module 3. It uses only lessons 3.1–3.5: third and mixed conditionals, <i>wish / if only</i>, regret vocabulary and Part 4 transformations.', [
    fill('Grammar cloze', 'Complete with a third conditional, a mixed conditional or <i>wish / if only</i>.', [
        'If I [had known] (know) it would rain, I would have brought an umbrella.', 'I [wish] I [were] (be) taller — it\'s a lifelong thing I cannot change.', 'If she [hadn\'t studied] (not / study) abroad, she [wouldn\'t speak] (not / speak) three languages today.', '[If only] I [had listened] (listen) to my parents\' advice back then!'], long=True, stage='Grammar'),
    circle('Choose the correct form', None, [
        'If I {had known*|would have known}, I would have helped.', 'I wish I {had|would have*} a car now.'.replace('{had|would have*}','{had*|would have}'), 'If only she {had called*|would call} earlier!', 'If he {had taken*|took} the job, he would be rich now.', 'I wish he {would stop*|stops} interrupting me.']),
    match('Vocabulary: regret and hypothesis', 'Draw a line from each expression to its meaning.', [
        ('in hindsight', 'Considering something after it happened.'), ('second thoughts', 'Starting to doubt a decision.'), ('looking back', 'Reflecting on the past.'), ('what if', 'Introducing a hypothetical.'), ('turning point', 'A moment of significant change.'), ('remorse', 'A deep feeling of guilt.')], stage='Vocabulary'),
    mcq('Mini-reading', 'Read the text. Circle A, B or C.', [
        ("What would not exist if she hadn't taken the job?", ['Her old job', 'The company', 'Her hometown'], 1), ('Does she regret her decision?', ['Yes, deeply', 'No', "Doesn't say"], 1), ('What does she sometimes wonder?', ['What if she had stayed', 'Why she left', 'Who her partner is'], 0)], cols=1, stage='Reading',
        pre=reading("If she hadn't taken that job in another city, she wouldn't have met her business partner, and the company they built together wouldn't exist today. Looking back, she sometimes wonders what if she had stayed — but she has no real regrets.", head='A turning point')),
    rewrite('Key-word transformation', KWR, [
        ("I didn't study, so I failed. (HAD)", "If I had studied, I wouldn't have failed."), ("I regret not going. (WISH)", 'I wish I had gone.'), ("I'm sure he didn't see us. (CAN'T)", "He can't have seen us.")], arrow=' →<br>'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Correct it.', [
        ('If I would have known, I would have helped.', 'If I had known, I would have helped.'), ('I wish I am taller.', 'I wish I were taller.'), ('I regret to have said that.', 'I regret saying that.'), ('If she studied more, she would have passed.', 'If she had studied more, she would have passed.')]),
    write('A turning point', 'Write 3–4 sentences about a turning point in your life, using a conditional and <i>wish / if only</i>.', 5, '', 0),
])
