import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../../scripts'))
from ws import *

I = "The exercises get harder step by step. Work through them in order, using only what you have learned in the lesson."
MOD = ('B2', 2, 'Degrees of Certainty')
P = 'b2/m2/'
TRAPS = '<strong>Watch out!</strong> '

# ------------------------------------------------------------------ 2.1
sheet(P + '01-grammar-future-perfect-continuous', *MOD, 'Grammar', 'Future Perfect &amp; Future Continuous', 1, I, [
    fill('Future perfect or continuous?', 'Complete with the future perfect or the future continuous of the verb in brackets.', [
        'By 2030, scientists [will have developed] (develop) a cure for many more diseases.', 'This time next week, I [will be relaxing] (relax) on a beach somewhere.', 'By the time you arrive, we [will have already finished] (already / finish) dinner.',
        "Don't call at 8 pm — I [will still be working] (still / work).", 'In ten years, most cars [will probably have become] (probably / become) fully electric.', 'At noon tomorrow, I [will be flying] (fly) to New York.'], long=True, stage='Warm-up',
         tip='<strong>Future continuous</strong> (<i>will be + -ing</i>) = in progress at a future moment. <strong>Future perfect</strong> (<i>will have + past participle</i>) = completed <em>before</em> a future moment (<i>by, by the time, before</i>).'),
    circle('Choose the best form', 'Circle the form that fits: an action in progress at a specific future time, or a completed action by a future point.', [
        'By December, she {will have finished*|will be finishing} her thesis.', 'At 10 am tomorrow, he {will have travelled|will be travelling*} to the conference.', 'By the end of the year, the company {will have opened*|will be opening} three new offices.',
        'This time next month, we {will have moved|will be moving*} house.', 'By 2050, many jobs {will have disappeared*|will be disappearing}.', "Don't phone at six — I {will have cooked|will be cooking*} dinner."], stage='Practice'),
    rewrite('Rewrite with the future perfect', 'Rewrite each sentence using the future perfect and the word in capitals if given.', [
        ('I will finish the report before Friday. (BY)', 'I will have finished the report by Friday.'), ('She will arrive and then we will start. (BEFORE)', 'She will have arrived before we start.'), ('They will build the bridge. It will be ready in 2028. (BY)', 'They will have built the bridge by 2028.'),
        ('In June, he will live here for ten years. (BY)', 'By June, he will have lived here for ten years.')], arrow=' →<br>'),
    rewrite('Key-word transformation', 'Rewrite the sentence so that it has a similar meaning to the first one. Use the word in capitals. Do not change the word.', [
        ('I will finish my homework before you arrive. (HAVE)', 'I will have finished my homework before you arrive.'), ("At 9 o'clock tomorrow I'll be in a meeting. (BE)", "At nine tomorrow I will be sitting in a meeting. / I will be in a meeting."),
        ('We will complete the project in December. (BY)', 'We will have completed the project by December.'), ('It will rain all day tomorrow. (BE)', 'It will be raining all day tomorrow.')], arrow=' →<br>', stage='Challenge'),
    rewrite('Error correction', 'Each sentence has one mistake. Rewrite it correctly.', [
        ('By next year, I will finished the course.', 'By next year, I will have finished the course.'), ('This time tomorrow, we will be arrived at the hotel.', 'This time tomorrow, we will have arrived at the hotel. / we will be arriving.'),
        ('By 2040, scientists will be curing many diseases already.', 'By 2040, scientists will have cured many diseases.'), ("She will have work here for ten years in June.", 'She will have worked here for ten years in June.'), ('At eight I will have been dinner.', 'At eight I will be having dinner.')], arrow=' →<br>'),
    cloze('Cloze', 'Complete the text with the correct future form of the verbs in brackets.', [
        'In 2050, life [will be] (be) very different. Most of us [will be working] (work) from home, and robots [will have taken over] (take over) many dangerous jobs. By the time my grandchildren are adults, cities [will have become] (become) greener and cars [will be flying] (fly).']),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Correct it.', [
        ("By the time you arrive, I'll finish.", "By the time you arrive, I'll have finished."), ('At eight tomorrow I will go to work.', 'At eight tomorrow I will be going to work.'), ('Next year I will have been twenty years here.', 'Next year I will have been here for twenty years.'),
        ('When you will arrive, we will have eaten.', 'When you arrive, we will have eaten.'), ('I will have been going to the gym tomorrow.', 'I will be going to the gym tomorrow.')], tip=TRAPS + 'No <i>will</i> after <i>when / by the time / before</i>. Spanish <i>habré terminado</i> = <i>I will have finished</i>.'),
    write('Your future', 'Write 3–4 sentences about your own life in 10 years, using the future perfect and the future continuous.', 5, '', 0),
])

# ------------------------------------------------------------------ 2.2
sheet(P + '02-grammar-past-speculation', *MOD, 'Grammar', 'Past Speculation — must / might / could / can\'t have', 2, I, [
    circle('Choose the best modal', None, [
        "The door is unlocked but no one's home — she {must|might*} have forgotten to lock it, or maybe she just popped out for a minute.", "He said he was in Rome that day, but I have a photo of him here — he {can't*|might} have been telling the truth.",
        "All the lights are off and the car's gone — they {must*|might} have left already.", "I'm not sure, but she {must|might*} have taken the earlier train; I really don't know.", 'The ground is completely dry, so it {can\'t*|might not} have rained last night.', "She looks exhausted — she {must*|can't} have slept well."], stage='Warm-up',
           tip='Past speculation: <strong>must have + pp</strong> (sure it happened) · <strong>might / may / could have + pp</strong> (possible) · <strong>can\'t / couldn\'t have + pp</strong> (sure it did not happen).'),
    fill('Perfect modals', 'Complete with the correct perfect modal of the verb in brackets.', [
        'The ground is completely dry, so it [can\'t have rained] (can\'t / rain) last night.', 'She looks exhausted — she [must not have slept] (must / not sleep) well.', "I'm not certain, but he [might have forgotten] (might / forget) about the meeting.",
        'They arrived two hours late, so their flight [must have been] (must / be) delayed.', 'Someone [could have broken] (could / break) the window — it was open all night.', 'It [can\'t have been] (can\'t / be) him — he was abroad.'], long=True),
    match('Evidence → deduction', 'Draw a line from each situation to the most logical deduction.', [
        ('The cake is missing and there are crumbs on the dog\'s face.', 'The dog must have eaten it.'), ('Nobody answered the door, but the lights were on and music was playing.', 'They might have been in the garden.'), ('The window is broken, but nothing was taken.', 'A burglar can\'t have been inside for long.'),
        ('He has a tan and a new suitcase.', 'He must have been on holiday.'), ('She was crying when she came back.', 'She might have had bad news.')], stage='Practice'),
    rewrite('Make the deduction', 'Write a deduction for each situation using <i>must / might / could / can\'t + have</i>.', [
        ('The cake is missing and there are crumbs on the dog\'s face.', 'The dog must have eaten the cake.'), ('Nobody answered the door, but the lights were on and music was playing.', 'They might have been in the garden / could not have heard the bell.'),
        ('The window is broken, but nothing in the house was taken.', 'Someone might have broken it by accident / a thief can\'t have been inside long.'), ('My friend didn\'t come to the party but was online all evening.', "He can't have been ill."), ('The streets are wet.', 'It must have rained.')], arrow=' →<br>'),
    rewrite('Key-word transformation', 'Rewrite the sentence so that it has a similar meaning to the first one. Use the word in capitals. Do not change the word.', [
        ("I'm sure he forgot his keys. (MUST)", 'He must have forgotten his keys.'), ('Perhaps she missed the bus. (MIGHT)', 'She might have missed the bus.'), ("It's impossible that they saw us. (CAN'T)", "They can't have seen us."), ('It is possible that he took the wrong road. (COULD)', 'He could have taken the wrong road.')], arrow=' →<br>', stage='Challenge'),
    rewrite('Error correction', 'Each sentence has one mistake. Rewrite it correctly.', [
        ('She must forget the keys.', 'She must have forgotten the keys.'), ("He can't be seen us — he was abroad.", "He can't have seen us — he was abroad."), ('They might had left already.', 'They might have left already.'), ('It must be rained last night.', 'It must have rained last night.'),
        ("She can't have to be tired.", "She can't be tired / can't have been tired.")], arrow=' →<br>'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Correct it.', [
        ("It's impossible that he has stolen it.", "He can't have stolen it."), ('She must to have forgotten.', 'She must have forgotten.'), ('He maybe has missed the train.', 'He might have missed the train.'), ("They can't have been to the party. (they did go)", "They must have been at the party."),
        ('It could be happened yesterday.', 'It could have happened yesterday.')], tip=TRAPS + '<i>No pudo haber ido</i> = <i>can\'t / couldn\'t have gone</i>. After <i>must / might / could</i> use <i>have + past participle</i> (not <i>be + -ed</i>).'),
    write('A mystery', 'Describe a real or invented mystery, then write 3 speculative deductions about it.', 5, '', 0),
])

# ------------------------------------------------------------------ 2.3
sheet(P + '03-vocabulary-science-society', *MOD, 'Vocabulary', 'Science &amp; Society', 3, I, [
    match('Term and definition', 'Draw a line from each term to its definition.', [
        ('breakthrough', 'A major, sudden discovery or advance.'), ('clinical trial', 'A test of a new treatment on real patients.'), ('ethical', 'Morally right or acceptable.'), ('groundbreaking', 'Completely new and innovative.'),
        ('peer review', 'Evaluation of research by other experts.'), ('hypothesis', 'An idea you test with experiments.')], stage='Warm-up'),
    fill('Complete with a science word', 'Use a word from the box.', [
        'The scientists need more [funding] to continue their research.', 'The new law is quite [controversial] — people are strongly divided about it.', 'There isn\'t enough [evidence] yet to prove the theory is correct.', '[Artificial intelligence] is increasingly used to diagnose diseases faster.',
        'The [experiment] was repeated three times to be sure.', 'Researchers must follow strict [ethical] guidelines.'], long=True, bank='funding · controversial · evidence · artificial intelligence · experiment · ethical'),
    circle('Odd one out', 'Circle the word that does not belong.', [
        '{breakthrough|discovery|controversy*|innovation}', '{ethical|moral|responsible|funding*}', '{hypothesis|theory|experiment|headline*}', '{doubt|suspect|question|confirm*}', '{unprecedented|groundbreaking|revolutionary|traditional*}'], sep=' — ', stage='Practice'),
    wordsearch('Science word search', 'Find the words in the grid.', ['experiment', 'evidence', 'hypothesis', 'discovery', 'research', 'ethical', 'funding', 'theory'], size=14),
    cross('Science crossword', 'Complete the crossword.', [('BREAKTHROUGH', 0, 0, 'A'), ('BENEFIT', 0, 0, 'D'), ('ETHICAL', 0, 2, 'D'), ('KNOWLEDGE', 0, 4, 'D'), ('HYPOTHESIS', 0, 6, 'D'), ('OUTCOME', 0, 8, 'D'), ('GENE', 0, 10, 'D')],
          {'BREAKTHROUGH': 'A sudden, important discovery.', 'BENEFIT': 'An advantage or good result.', 'ETHICAL': 'Morally right.', 'KNOWLEDGE': 'What you know and understand.', 'HYPOTHESIS': 'An idea to be tested.', 'OUTCOME': 'The result of an experiment.', 'GENE': 'A unit of heredity in DNA.'}, stage='Challenge'),
    rewrite('Say it more precisely', 'Rewrite each sentence using a more advanced word from this lesson.', [
        ('There was a very important new discovery in cancer research.', 'There was a groundbreaking breakthrough in cancer research.'), ('Many people strongly disagree about the new law.', 'The new law is controversial.'), ('We need more money for the research.', 'We need more funding for the research.'),
        ('Scientists tested the new medicine on people.', 'Scientists ran a clinical trial of the new medicine.')], arrow=' →<br>'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Correct it.', [
        ('The scientific are working on a vaccine.', 'The scientists are working on a vaccine.'), ('It is a very actual problem.', 'It is a very current problem.'), ('The investigation shows a lot of progress.', 'The research shows a lot of progress.'), ('They made an experiment.', 'They carried out / did an experiment.'),
        ('I assisted a conference about it.', 'I attended a conference about it.')], tip=TRAPS + 'False friends: <i>investigación</i> = <i>research</i> (<i>investigation</i> = police inquiry); <i>científico</i> (noun) = <i>scientist</i>; <i>actual</i> = <i>current</i>.'),
    write('Your opinion', 'What is a scientific development you find exciting or worrying? Why? (4–5 sentences)', 5, '', 0),
])

# ------------------------------------------------------------------ 2.4
RT = reading("For decades, marine biologists assumed that the deep ocean was a relatively quiet place, home to a handful of hardy species adapted to darkness and pressure. New research is quietly overturning that assumption. Using underwater microphones capable of detecting sounds far beyond human hearing, scientists have recorded an astonishing range of clicks, groans, and songs coming from creatures previously thought to be silent.",
             "One researcher, who has spent fifteen years studying these recordings, admits she initially dismissed some of the sounds as equipment malfunctions. It was only after repeated recordings, in different locations and years apart, that her team accepted the sounds were genuine — and, more strikingly, that many species seemed to be communicating in patterns rather than making random noise.",
             "The implications extend well beyond biology. If deep-sea creatures rely on sound to navigate and communicate, the growing noise from shipping and industrial activity may be disrupting ecosystems in ways no one has yet measured. Some scientists now argue that ocean noise pollution deserves the same level of concern currently given to plastic waste — a comparison that would have seemed exaggerated only a decade ago.", head='The Silent Ocean')
sheet(P + '04-reading-inference', *MOD, 'Reading', 'The Silent Ocean — Reading for Inference', 4,
      'Read the text. Some answers require <strong>inference</strong> — you must understand what the writer implies, not just what is stated.', [
    mcq('Choose the correct answer', 'Circle A, B, C or D.', [
        ('What did scientists previously believe about the deep ocean?', ['It was full of loud creatures', 'It was a relatively silent place', 'It had no life at all', 'It was too dangerous to study'], 1), ('Why did the researcher initially doubt the recordings?', ['She thought they were fake', 'She suspected equipment problems', "She didn't believe in deep-sea life", "She hadn't recorded them herself"], 1),
        ('What convinced the team the sounds were genuine?', ['A single very clear recording', 'Another scientist confirmed it', 'Repeated recordings over time and locations', 'A published study by another team'], 2), ('What can be inferred about the comparison to plastic waste?', ['It shows how seriously some scientists now view the issue', 'It proves the two problems are identical', 'It shows plastic waste is no longer a concern', 'It was made to reduce alarm about noise pollution'], 0)], cols=1, stage='Exam questions'),
    tf('True, False or Doesn\'t say?', None, [
        ('The recordings only happened once.', False, 'repeated recordings'), ('The species communicate in patterns, not random noise.', True, None), ('Shipping noise has already been proven to harm ecosystems.', False, 'it may be disrupting — not proven'), ('The researcher has studied the recordings for fifteen years.', True, None),
        ('Scientists agree that noise pollution is worse than plastic waste.', False, 'some scientists argue it deserves the same concern')], stage='Practice'),
    rewrite('Vocabulary in context', 'Find a word or phrase in the text with the same meaning.', [
        ('to reject or refuse to consider →', 'dismissed'), ('the effects or consequences of something →', 'implications'), ('able to survive hard conditions →', 'hardy'), ('amazing, surprising →', 'astonishing'), ('really true, not fake →', 'genuine')], arrow=' '),
    match('Reference', 'Draw a line from each word in the text to what it refers to.', [
        ('"that assumption"', 'the deep ocean was quiet'), ('"these recordings"', 'the sounds recorded underwater'), ('"her team"', 'the researcher and her colleagues'), ('"a comparison"', 'noise pollution vs plastic waste')]),
    fill('Language from the text', 'Complete with the correct form.', [
        'Scientists [had assumed] (assume) for decades that the deep ocean was silent.', 'The microphones [are capable of] (be capable of) detecting sounds beyond human hearing.', 'The growing noise [may be disrupting] (may / disrupt) ecosystems.', 'The comparison [would have seemed] (seem) exaggerated a decade ago.'], long=True),
    rewrite('Infer the meaning', 'Answer in your own words.', [
        ('Why does the writer use the word "quietly" in "quietly overturning that assumption"?', 'To show the change is happening without much public attention.'), ('What does the final sentence suggest about attitudes to noise pollution?', 'That attitudes have changed: the issue is now taken more seriously.'),
        ('What is the writer\'s attitude to the new research?', 'Positive and impressed.')], arrow=' →<br>', stage='Challenge'),
    cloze('Summary', 'Complete the summary with words from the box.', [
        'Marine biologists used to believe the deep ocean was [silent], but new [microphones] have recorded many sounds. At first, a researcher [dismissed] some of them as equipment faults, but repeated recordings proved the sounds were [genuine]. The [findings] may have [implications] for how we protect the ocean.'], bank='silent · microphones · dismissed · genuine · findings · implications'),
    write('Your view', 'Write 4–5 sentences on how important you think ocean noise pollution is compared with other environmental problems. Use at least one modal of speculation.', 5, '', 0),
], pre=RT)

# ------------------------------------------------------------------ 2.5
TASK = '<div class="reading-text"><p><strong>Task.</strong> Your English teacher has asked you to write an essay for homework, giving your opinion on the following statement:</p><p><em>"Within the next fifty years, scientific progress will have solved most of humanity\'s biggest problems."</em></p><p>Write your essay, giving reasons for your opinion. Write about 140–190 words.</p></div>'
sheet(P + '05-writing-speculative-essay', *MOD, 'Writing', 'A Speculative Essay on the Future of Science', 5,
      'Today you write an FCE-style essay. Plan your arguments first. In a good essay you give your <strong>opinion</strong>, support it with <strong>reasons and examples</strong> and briefly address a <strong>counter-argument</strong>.', [
    match('Essay structure', 'Draw a line from each part of an essay to its function.', [
        ('Introduction', 'present the topic and your opinion'), ('Argument 1', 'first reason with an example'), ('Argument 2', 'second reason with an example'), ('Counter-argument', 'briefly mention the other side'), ('Conclusion', 'restate your opinion')], stage='Warm-up'),
    fill('Language of speculation', 'Complete with <i>will have, might, could, is likely to, is bound to</i>.', [
        'By 2070, scientists [will have] cured most diseases.', 'Technology [might] solve many problems, but not all of them.', 'Climate change [is likely to] get worse unless we act.', 'Progress [could] bring new problems as well.', 'Inequality [is bound to] continue.', 'It [may] be impossible to solve everything.'], long=True),
    rewrite('Formal linkers', 'Rewrite each sentence using the linker in brackets.', [
        ("Science can solve problems. It can create new ones. (However)", 'Science can solve problems. However, it can also create new ones.'), ('Many diseases will be cured. Inequality will remain. (Nevertheless)', 'Many diseases will be cured. Nevertheless, inequality will remain.'),
        ('Technology is advancing fast. We must be careful. (Therefore)', 'Technology is advancing fast. Therefore, we must be careful.')], arrow=' →<br>', stage='Practice'),
    circle('Choose the best linker', None, [
        'Science has improved our lives. {However*|Therefore}, it has also created new problems.', 'Many people believe in progress. {In addition*|On the contrary}, others are more cautious.', 'Medicine has improved. {As a result*|On the other hand}, people live longer.', '{In my opinion*|At first}, science is not enough.', '{Firstly*|Finally}, science has made life easier.'], cols=1),
    rewrite('Plan your arguments', 'Make notes (words, not sentences).', [
        ('Do you agree or disagree with the statement?', ''), ('Reason 1 (with an example)', ''), ('Reason 2 (with an example)', ''), ("A counter-argument you'll briefly address", '')], arrow=' ', stage='Challenge'),
    rewrite('Speculative language', 'Before you write, note down one sentence using the future perfect and one using a modal of speculation (might / could / may).', [
        ('Future perfect:', ''), ('Modal of speculation:', '')], arrow=' '),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Correct it.', [
        ('In conclusion, I am agree with the statement.', 'In conclusion, I agree with the statement.'), ('Moreover of that, science will help us.', 'Moreover, science will help us.'), ('On the contrary, some people think science is bad. (neutral contrast)', 'On the other hand, some people think science is bad.'),
        ('I think that science will have solve all problems.', 'I think that science will have solved all problems.')]),
    write('Write your essay', 'Write your essay for the task above (140–190 words). Include an introduction, your arguments, a brief counter-argument and a conclusion.', 14, '', 0),
], pre=TASK)

# ------------------------------------------------------------------ 2.6
sheet(P + '06-review-module-2', *MOD, 'General Review', 'Module 2 Review — Degrees of Certainty', 6,
      'This is the review of Module 2. It uses only lessons 2.1–2.5: future perfect and continuous, past speculation, science and society, inference.', [
    fill('Grammar cloze', 'Complete with the future perfect, future continuous or a modal of past speculation.', [
        'By 2040, researchers [will probably have developed] (probably / develop) new treatments for many diseases we cannot cure today.', 'This time next year, I [will be studying] (study) at a different university.', 'The lights in the lab are off — the scientists [must have finished] (must / finish) for the day.',
        "I'm not sure, but the results [might have been] (might / be) affected by the equipment problem.", 'By the end of this project, we [will have already collected] (already / collect) years of data.'], long=True, stage='Grammar'),
    circle('Choose the correct form', None, [
        'By next week, I {will finish|will have finished*} the report.', 'She {must|can\'t*} have seen us — she was in another city.', 'At six I {will have been cooking|will be cooking*}.', 'They {might|must} have taken the wrong turn, but we are not sure.'.replace('{might|must}','{might*|must}'), 'This time tomorrow, I {will lie|will be lying*} on a beach.']),
    match('Vocabulary: science and society', 'Draw a line from each word to its meaning.', [
        ('breakthrough', 'A major discovery.'), ('controversial', 'Causing strong disagreement.'), ('ethical', 'Morally acceptable.'), ('funding', 'Money to support research.'), ('hypothesis', 'An idea to be tested.'), ('evidence', 'Facts that show something is true.')], stage='Vocabulary'),
    mcq('Mini-reading', 'Read the text. Circle A, B or C.', [
        ('What did the team first assume about the strange results?', ['They were correct', 'There was an equipment fault', 'Another team had made a mistake'], 1), ('How did they confirm the discovery was real?', ['By asking another scientist', 'By repeating the experiment elsewhere', 'By reading about it online'], 1), ('What has the finding caused?', ['Controversy', 'Silence', 'A new law'], 0)], cols=1, stage='Reading',
        pre=reading("The research team initially doubted their results, assuming a fault in their equipment. Only after repeating the experiment in three different laboratories did they accept the discovery was genuine. The finding has already sparked considerable controversy in the scientific community.", head='A new discovery')),
    rewrite('Key-word transformation', 'Rewrite the sentence so that it has a similar meaning to the first one. Use the word in capitals. Do not change the word.', [
        ("I'm sure he forgot. (MUST)", 'He must have forgotten.'), ('I will complete it before July. (HAVE)', 'I will have completed it by July.'), ("It's impossible that she saw us. (CAN'T)", "She can't have seen us.")], arrow=' →<br>'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Correct it.', [
        ("By the time you arrive, I'll finish.", "By the time you arrive, I'll have finished."), ("It's impossible that he has stolen it.", "He can't have stolen it."), ('They made an experiment.', 'They did / carried out an experiment.'), ('She must to have forgotten.', 'She must have forgotten.')]),
    write('Speculation', 'Write 3–4 sentences speculating about a scientific development in the next 20 years, using the future perfect or a modal of speculation.', 5, '', 0),
])
