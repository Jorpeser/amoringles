import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../../scripts'))
from ws import *

I = "The exercises get harder step by step. Work through them in order, using only what you have learned in the lesson."
MOD = ('B2', 5, 'Advanced Reporting')
P = 'b2/m5/'
TRAPS = '<strong>Watch out!</strong> '
KWR = 'Rewrite the sentence so that it has a similar meaning to the first one. Use the word in capitals. Do not change the word.'

# ------------------------------------------------------------------ 5.1
sheet(P + '01-grammar-reporting-verbs-gerund', *MOD, 'Grammar', 'Reporting Verbs + -ing (suggest doing, admit doing…)', 1, I, [
    rewrite('Report with verb + -ing', 'Rewrite each quote using the reporting verb given.', [
        ('"Why don\'t we take a break?" she said. (suggest)', 'She suggested taking a break.'), ('"OK, it was me, I broke it," he said. (admit)', 'He admitted breaking it.'), ('"I didn\'t take the money," he said. (deny)', 'He denied taking the money.'),
        ('"You should book early," she said. (recommend)', 'She recommended booking early.'), ('"I\'ll risk telling the truth," he thought. (risk)', 'He risked telling the truth.')], arrow=' →<br>', stage='Warm-up',
            tip='<strong>Verb + -ing</strong>: admit, deny, suggest, recommend, risk, avoid, consider, mention, regret. <strong>Verb + to + infinitive</strong>: agree, refuse, promise, offer, threaten. After <i>suggest</i> never use <i>to</i> + infinitive.'),
    fill('Complete with the correct form', 'Use the -ing form of the verb in brackets.', [
        'He denied [breaking] (break) the window.', 'She recommended [booking] (book) the tickets early.', 'They admitted [making] (make) a mistake in the report.', 'I\'d suggest [arriving] (arrive) a little earlier next time.', 'He considered [moving] (move) abroad.', 'She mentioned [seeing] (see) him at the party.'], long=True),
    circle('-ing or to + infinitive?', None, [
        'She suggested {to leave|leaving*} early.', 'He refused {to answer*|answering}.', 'They admitted {to be|being*} late.', 'She promised {to call*|calling} me.', 'He denied {to have taken|having taken*} the money.', 'I recommend {to visit|visiting*} the old town.'], stage='Practice'),
    rewrite('Key-word transformation', KWR, [
        ('"Let\'s go to the cinema," said Anna. (SUGGESTED)', 'Anna suggested going to the cinema.'), ('He said he had never been there. (DENIED)', 'He denied ever having been there.'), ('"I\'ll pay," he said. (OFFERED)', 'He offered to pay.'), ('She said she had forgotten the keys. (ADMITTED)', 'She admitted forgetting / having forgotten the keys.')], arrow=' →<br>', stage='Challenge'),
    rewrite('Error correction', 'Each sentence has one mistake. Rewrite it correctly.', [
        ('She suggested to leave early.', 'She suggested leaving early.'), ('He denied to take the money.', 'He denied taking the money.'), ('They admitted to made a mistake.', 'They admitted making a mistake.'), ('I recommend to book early.', 'I recommend booking early.'), ('She suggested me to go.', 'She suggested that I go / suggested going.')], arrow=' →<br>'),
    match('Match the report', 'Draw a line from each direct quote to the best report.', [
        ('"Sorry, I took your pen."', 'He admitted taking my pen.'), ('"I never touched it!"', 'He denied touching it.'), ('"How about trying the new café?"', 'She suggested trying the new café.'), ('"You really should visit Rome."', 'She recommended visiting Rome.'), ('"Maybe I\'ll change jobs."', 'He is considering changing jobs.')]),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Correct it.', [
        ('He suggested that we to go.', 'He suggested that we go. / He suggested going.'), ('She told me suggested me to rest.', 'She suggested that I rest.'), ('He denied that he to be there.', 'He denied being there.'), ('He admitted that to have lied.', 'He admitted having lied / lying.'), ('She recommended me to see it.', 'She recommended seeing it / She recommended it to me.')],
            tip=TRAPS + '<i>sugerir hacer</i> = <i>suggest doing</i> (not <i>suggest to do</i>). <i>recommend</i> and <i>suggest</i> take <i>that + subject</i> or <i>-ing</i>.'),
    write('Report a conversation', 'Write 3 sentences reporting things people have said to you recently, using <i>suggest, admit, deny, recommend</i>.', 4, '', 0),
])

# ------------------------------------------------------------------ 5.2
sheet(P + '02-grammar-reporting-verbs-preposition-gerund', *MOD, 'Grammar', 'Reporting Verbs + Preposition + -ing (accuse of, insist on…)', 2, I, [
    match('Verb and preposition', 'Draw a line from each verb to its preposition.', [
        ('accuse someone', 'of (doing something)'), ('insist', 'on (doing something)'), ('apologise', 'for (doing something)'), ('congratulate someone', 'on (achieving something)'), ('blame someone', 'for (doing something)'), ('thank someone', 'for (doing something)')], stage='Warm-up'),
    fill('Verb + preposition + -ing', 'Complete with the correct form.', [
        'She accused him [of lying] (lie) about the accident.', 'He insisted [on paying] (pay) for everyone\'s dinner.', 'They apologised [for being] (be) late to the meeting.', 'I congratulated her [on winning] (win) the award.', 'She blamed him [for losing] (lose) the keys.', 'He thanked us [for helping] (help) him.'], long=True),
    rewrite('Report with a preposition', 'Rewrite each quote using the reporting verb given.', [
        ('"You stole my idea!" she said to him. (ACCUSED)', 'She accused him of stealing her idea.'), ('"I\'m sorry I\'m late," he said. (APOLOGISED)', 'He apologised for being late.'), ('"Well done on passing!" she said to me. (CONGRATULATED)', 'She congratulated me on passing.'),
        ('"I\'ll drive, I insist," he said. (INSISTED)', 'He insisted on driving.'), ('"It\'s your fault we lost," she said to him. (BLAMED)', 'She blamed him for losing.')], arrow=' →<br>', stage='Practice'),
    circle('Choose the correct preposition', None, [
        'She accused him {of*|for} stealing.', 'He insisted {in|on*} paying.', 'They apologised {for*|of} the delay.', 'I congratulated her {for|on*} her promotion.', 'He was blamed {for*|of} the mistake.', 'She is famous {for*|of} her cooking.']),
    rewrite('Key-word transformation', KWR, [
        ('"You copied my homework," said Tom to Ana. (ACCUSED)', 'Tom accused Ana of copying his homework.'), ('"I insist on seeing the manager," said the customer. (INSISTED)', 'The customer insisted on seeing the manager.'), ('"Congratulations on your new job!" she told him. (CONGRATULATED)', 'She congratulated him on his new job / on getting his new job.'),
        ('"Sorry for waking you," he said. (APOLOGISED)', 'He apologised for waking me / us up.')], arrow=' →<br>', stage='Challenge'),
    rewrite('Error correction', 'Each sentence has one mistake. Rewrite it correctly.', [
        ('He insisted to pay the bill.', 'He insisted on paying the bill.'), ('She accused him to steal the idea.', 'She accused him of stealing the idea.'), ('I apologise for to be late.', 'I apologise for being late.'), ('He congratulated me for pass the exam.', 'He congratulated me on passing the exam.'),
        ('They blamed her of the mistake.', 'They blamed her for the mistake.')], arrow=' →<br>'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Correct it.', [
        ('He insisted in coming.', 'He insisted on coming.'), ('She accused me to be a liar.', 'She accused me of being a liar.'), ('I congratulate you for your win.', 'I congratulate you on your win.'), ('He apologised me for being late.', 'He apologised to me for being late.'), ('They were blamed of the crime.', 'They were blamed for the crime.')],
            tip=TRAPS + 'English prepositions differ from Spanish: <i>acusar de, insistir en, felicitar por</i> = <i>accuse of, insist on, congratulate on</i>. After a preposition: <strong>-ing</strong>.'),
    write('A disagreement', 'Write 3–4 sentences describing a disagreement (real or invented), using at least two verbs from Exercise 1.', 5, '', 0),
])

# ------------------------------------------------------------------ 5.3
sheet(P + '03-vocabulary-debate-opinion', *MOD, 'Vocabulary', 'Debate &amp; Opinion', 3, I, [
    match('Verb and meaning', 'Draw a line from each verb to its meaning.', [
        ('contend', 'To argue strongly that something is true.'), ('refute', 'To prove an argument is wrong.'), ('concede', 'To admit that part of an opposing argument is correct.'), ('stand by', 'To continue supporting a statement despite criticism.'), ('dispute', 'To argue that something is wrong.'), ('maintain', 'To keep saying that something is true.')], stage='Warm-up'),
    fill('Complete with a debate word', 'Use a verb from the box in the correct form.', [
        'The scientist [refuted] that the theory was based on outdated evidence, easily proving it wrong.', 'Although she disagreed overall, she [conceded] that the other side made one fair point.', 'Despite the criticism, the politician continued to [stand by] his original statement.',
        'The lawyer [contends] that the evidence clearly supports her client\'s innocence.', 'They [dispute] the results of the study.', 'He [maintains] that he is innocent.'], long=True, bank='refuted · conceded · stand by · contends · dispute · maintains'),
    circle('Odd one out', None, [
        '{refute|concede|contend|subscription*}', '{argument|debate|dispute|merger*}', '{agree|concede|accept|reject*}', '{claim|assert|maintain|ignore*}', '{evidence|proof|facts|opinion*}'], sep=' — ', stage='Practice'),
    wordsearch('Debate word search', 'Find the words in the grid.', ['debate', 'argue', 'dispute', 'concede', 'refute', 'contend', 'claim', 'opinion'], size=13),
    cross('Argument crossword', 'Complete the crossword.', [('ARGUMENT', 0, 0, 'A'), ('ADMIT', 0, 0, 'D'), ('GUILTY', 0, 2, 'D'), ('MOTION', 0, 4, 'D'), ('NEUTRAL', 0, 6, 'D')],
          {'ARGUMENT': 'A reason given to support an idea.', 'ADMIT': 'To say that something is true, often unwillingly.', 'GUILTY': 'Having done something wrong.', 'MOTION': 'A proposal to be debated.', 'NEUTRAL': 'Not taking either side.'}, stage='Challenge'),
    rewrite('Say it with a debate verb', 'Rewrite each sentence using a verb from this lesson.', [
        ('She said that the idea was wrong and proved it.', 'She refuted the idea.'), ('He kept saying he was right, even when everyone criticised him.', 'He stood by his statement.'), ('She admitted the other side had a fair point.', 'She conceded that the other side had a fair point.'), ('The author argues strongly that taxes should fall.', 'The author contends that taxes should fall.')], arrow=' →<br>'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Correct it.', [
        ('The debate was very polemic.', 'The debate was very controversial.'), ('He made a discussion with his boss. (a fight)', 'He had an argument with his boss.'), ('I am agree with your opinion.', 'I agree with your opinion.'), ('He pretended to convince me. (tried)', 'He tried to convince me.'), ('In my opinion is a good idea.', 'In my opinion, it is a good idea.')],
            tip=TRAPS + 'False friends: <i>discusión</i> (fight) = <i>argument</i>; <i>pretender</i> = <i>try / intend</i>; <i>polémico</i> = <i>controversial</i>.'),
    write('A debate topic', 'Describe a topic people often debate, using at least two words from this lesson (4–5 sentences).', 5, '', 0),
])

# ------------------------------------------------------------------ 5.4
RT = reading("Supporters of free university education contend that education is a public good, not a private privilege, and that a country's future depends on giving every talented student, regardless of income, the chance to study. They point to countries with free or heavily subsidised universities, arguing that these systems produce highly skilled workforces without saddling graduates with decades of debt.",
             "Critics refute this view, insisting that \"free\" education is never truly free — someone still pays, usually through higher taxes. They contend that charging fees encourages students to choose degrees more carefully and take their studies more seriously, since they have a direct financial stake in the outcome.",
             "Some economists concede that certain fields, like medicine, may deserve public funding, but stand by the idea that a blanket free-for-all policy would be financially unsustainable. Both sides agree that access to education matters — the real disagreement, it seems, is over who should pay for it, and how much choice students should have as a result.", head='Should University Be Free?')
sheet(P + '04-reading-debate-article', *MOD, 'Reading', 'Should University Be Free?', 4,
      'Read the article. It reports <strong>both sides</strong> of a debate with reporting verbs. Notice how the writer stays neutral.', [
    mcq('Choose the correct answer', 'Circle A, B, C or D.', [
        ('What do supporters of free education argue?', ['Education is a private privilege', 'Education is a public good', "University isn't important", 'Fees should increase'], 1), ('What do critics say about "free" education?', ["It doesn't really exist", "It's always the best option", 'It has no downsides', "It's cheaper than paid education"], 0),
        ('What do some economists concede?', ['All education should be free', 'Certain fields might deserve public funding', 'No fields deserve funding', 'Fees should be doubled'], 1), ('What do both sides agree on?', ['Nothing at all', 'That access to education matters', 'That fees should be abolished', "That university isn't necessary"], 1)], cols=1, stage='Understanding'),
    rewrite('Find the reporting verbs', 'Find and copy 3 different reporting or debate verbs used in the text.', [
        ('1', 'e.g. contend'), ('2', 'e.g. refute'), ('3', 'e.g. concede / insist / stand by / argue')], arrow=' → '),
    tf('Right, Wrong or Doesn\'t say?', None, [
        ('Critics believe that fees make students more serious.', True, None), ('Every country offers free university education.', False, 'only some countries'), ('Economists agree that all fields deserve public funding.', False, 'some economists concede only certain fields'),
        ('The writer clearly supports free education.', False, "the writer stays neutral"), ('Graduates of free systems have no debt.', False, 'the article says without decades of debt')], stage='Practice'),
    match('Words in context', 'Draw a line from each word to its meaning.', [
        ('privilege', 'a special advantage'), ('subsidised', 'partly paid for by the government'), ('saddle with', 'give a heavy burden to'), ('blanket', 'applying to everything'), ('unsustainable', 'impossible to continue')]),
    fill('Reporting in context', 'Complete with the correct form.', [
        'Supporters [contend] that education is a public good.', 'Critics insist [on] the idea that nothing is free.', 'Some economists [concede] that certain fields deserve funding.', 'They [stand by] the idea that a blanket policy would be unsustainable.'], long=True),
    rewrite('Report both sides', 'Report each view with a reporting verb (verb + -ing, or verb + that).', [
        ('"Education is a public good," say the supporters.', 'Supporters contend that education is a public good.'), ('"Nothing is free; someone always pays," say the critics.', 'Critics insist that nothing is free.'), ('"Medicine should be funded," admit some economists.', 'Some economists concede that medicine should be funded.')], arrow=' →<br>', stage='Challenge'),
    write('Your opinion', 'Which side of this debate do you agree with more, and why? Write 5–6 sentences. Use a connector of contrast and at least one reporting verb.', 6, '', 0),
], pre=RT)

# ------------------------------------------------------------------ 5.5
TASK = '<div class="reading-text"><p><strong>Task.</strong> Write an essay discussing the following statement:</p><p><em>"Social media does more harm than good."</em></p><p>Present arguments for and against, and give your own conclusion. Write about 140–190 words.</p></div>'
sheet(P + '05-writing-discursive-essay', *MOD, 'Writing', 'A Discursive Essay (Two Sides of an Argument)', 5,
      'Today you write a <strong>discursive essay</strong>: present arguments for and against, then give your own conclusion. Plan both sides before you write.', [
    match('Discursive essay structure', 'Draw a line from each part to its function.', [
        ('Introduction', 'present the topic and the debate'), ('For paragraph', 'arguments supporting the statement'), ('Against paragraph', 'arguments opposing the statement'), ('Conclusion', 'summarise and give your own view')], stage='Warm-up'),
    fill('Connectors of contrast', 'Complete with <i>On the one hand, On the other hand, Nevertheless</i> or <i>Despite this</i>.', [
        '[On the one hand], social media helps people stay connected across distances.', '[On the other hand], it can also contribute to anxiety and comparison.', 'Some studies show clear benefits. [Nevertheless], concerns about mental health remain.', '[Despite this], most people say they could not imagine giving it up completely.'], long=True),
    rewrite('Use reporting verbs', 'Rewrite each statement with a reporting verb (contend, argue, claim, admit, insist, deny).', [
        ('Some experts say social media is addictive.', 'Some experts contend that social media is addictive.'), ('Critics say that it harms privacy.', 'Critics argue that it harms privacy.'), ('Even fans say that it wastes time.', 'Even fans admit that it wastes time.'), ('Companies say they protect users.', 'Companies claim to protect users.')], arrow=' →<br>', stage='Practice'),
    circle('Choose the best phrase', None, [
        '{It is often argued that*|I am sure that} social media is harmful.', '{Admittedly*|Obviously}, it has some benefits.', '{All things considered*|Firstly}, I believe the benefits outweigh the risks.', '{Nevertheless*|Therefore}, there are serious drawbacks.', '{One argument against this is that*|I hate that} it takes too much time.'], cols=1),
    rewrite('Plan both sides', 'Make notes (words, not sentences).', [
        ('Arguments FOR the statement:', ''), ('Arguments AGAINST the statement:', ''), ('Your conclusion:', '')], arrow=' ', stage='Challenge'),
    rewrite('Language to include', 'Before you write, note one reporting verb + -ing, one verb + preposition + -ing and two connectors you will use.', [
        ('Reporting verbs:', ''), ('Connectors:', '')], arrow=' '),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Correct it.', [
        ('Social networks are a lot useful.', 'Social networks are very useful.'), ('In my opinion is dangerous for teenagers.', 'In my opinion, it is dangerous for teenagers.'), ('Despite of the risks, many people use it.', 'Despite the risks, many people use it.'), ('Finally, I am in favour of to limit it.', 'Finally, I am in favour of limiting it.'),
        ('Nowadays the people spend too much time online.', 'Nowadays people spend too much time online.')]),
    write('Write your essay', 'Write your essay for the task above (140–190 words), presenting both sides before giving your conclusion.', 14, '', 0),
], pre=TASK)

# ------------------------------------------------------------------ 5.6
sheet(P + '06-review-module-5', *MOD, 'General Review', 'Module 5 Review — Advanced Reporting', 6,
      'This is the review of Module 5. It uses only lessons 5.1–5.5: reporting verbs with -ing and preposition + -ing, debate vocabulary and discursive essays.', [
    fill('Grammar cloze', 'Complete with a reporting verb pattern (verb + -ing, or verb + preposition + -ing).', [
        'He denied [taking] (take) the money.', 'She suggested [postponing] (postpone) the meeting until Friday.', 'They accused him [of lying] (lie) about the results.', 'She insisted [on paying] (pay) for the damage herself.', 'He admitted [forgetting] (forget) about the deadline completely.', 'I congratulated her [on finishing] (finish) the marathon.'], long=True, stage='Grammar'),
    circle('Choose the correct form', None, [
        'She suggested {to leave|leaving*}.', 'He insisted {on*|in} paying.', 'They accused her {of*|for} lying.', 'I apologise {for*|of} being late.', 'He admitted {having made*|to make} a mistake.']),
    match('Vocabulary: debate and opinion', 'Draw a line from each word to its meaning.', [
        ('contend', 'Argue strongly for.'), ('refute', 'Prove wrong.'), ('concede', 'Admit a point is fair.'), ('stand by', 'Continue supporting despite criticism.'), ('dispute', 'Argue that something is wrong.'), ('maintain', 'Keep saying something is true.')], stage='Vocabulary'),
    mcq('Mini-reading', 'Read the text. Circle A, B or C.', [
        ('What does the union argue?', ['Wages are too high', "Wages haven't kept up with costs", 'Nothing needs to change'], 1), ('Does management agree a large increase is possible right now?', ['Yes', 'No', "Doesn't say"], 1), ('What does management concede?', ['Some adjustment may be needed', 'Wages are too low', 'The union is right about everything'], 0)], cols=1, stage='Reading',
        pre=reading("The union contends that wages haven't kept up with the cost of living. Management concedes that some adjustment may be needed, but stands by its position that a large increase isn't currently possible.", head='A heated debate')),
    rewrite('Key-word transformation', KWR, [
        ('"Let\'s have lunch," she said. (SUGGESTED)', 'She suggested having lunch.'), ('"You lied to me!" she said to him. (ACCUSED)', 'She accused him of lying to her.'), ('"I\'ll pay," he said, "I insist." (INSISTED)', 'He insisted on paying.')], arrow=' →<br>'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Correct it.', [
        ('He suggested to go home.', 'He suggested going home.'), ('She insisted in coming.', 'She insisted on coming.'), ('I am agree with the idea.', 'I agree with the idea.'), ('They accused him to steal.', 'They accused him of stealing.')]),
    write('A disagreement', 'Write 3–4 sentences summarising a disagreement (real or invented), using reporting verbs from this module.', 5, '', 0),
])
