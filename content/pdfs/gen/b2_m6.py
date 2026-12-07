import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../../scripts'))
from ws import *

I = "The exercises get harder step by step. Work through them in order, using only what you have learned in the lesson."
MOD = ('B2', 6, 'Lexical Precision')
P = 'b2/m6/'
TRAPS = '<strong>Watch out!</strong> '
KWR = 'Rewrite the sentence so that it has a similar meaning to the first one. Use the word in capitals. Do not change the word.'

# ------------------------------------------------------------------ 6.1
sheet(P + '01-grammar-word-formation', *MOD, 'Grammar / Lexis', 'Word Formation (FCE Use of English Part 3)', 1, I, [
    fill('Complete with the correct word form', 'Use the word in capitals to form a word that fits the gap.', [
        'The interview went really well and I felt very [confident]. (CONFIDENCE)', 'The results were a huge [disappointment] to everyone on the team. (DISAPPOINT)', 'Her decision to resign was completely [unexpected]. (EXPECT)', 'They showed great [patience] during the difficult negotiations. (PATIENT)',
        'The new policy has caused a lot of [confusion] among staff. (CONFUSE)', 'He gave a very [detailed] explanation of the process. (DETAIL)'], long=True, stage='Warm-up',
         tip='Decide first the <strong>part of speech</strong> you need (noun, adjective, adverb, verb), then add the <strong>suffix / prefix</strong>. Check for a <strong>negative</strong> (un-, in-, im-, dis-, ir-, il-) or a <strong>plural</strong>.'),
    fill('Prefixes and suffixes', 'Add a prefix or suffix to complete each word so it fits the sentence.', [
        'I completely [mis]understood the instructions and did it wrong. (mis-)', 'The contract will be [de]activated if payment isn\'t received. (de-)', 'She is a very thought[ful] person — always thinking of others. (suffix)', 'His behaviour was totally [ir]responsible. (ir-)',
        'It is [im]possible to finish by Friday. (im-)', 'He is a [dis]honest man — he never tells the truth. (dis-)'], long=True),
    grid('Word family', 'Complete the table with the missing forms.', ['Verb', 'Noun', 'Adjective'], [
        ['succeed', '', ''], ['', 'disappointment', ''], ['differ', '', ''], ['decide', '', ''], ['', 'creation', '']],
         ['succeed → success → successful', 'disappoint → disappointment → disappointing / disappointed', 'differ → difference → different', 'decide → decision → decisive', 'create → creation → creative'], 5, stage='Practice'),
    circle('Choose the correct form', None, [
        'He drove {careful|carefully*}.', 'It was a {success|successful*} project.', 'The {different|difference*} between the two is small.', 'She is very {creation|creative*}.', 'We need a {decide|decision*} soon.', 'They were {disappointing|disappointed*} with the result.']),
    fill('Word formation cloze', 'Use the word in capitals to form a word that fits the gap.', [
        'The [popularity] of online learning has grown fast. (POPULAR)', 'She gave a [convincing] argument. (CONVINCE)', 'The [government] announced new rules. (GOVERN)', 'It was a [breathtaking] view. (BREATH)', 'The [employees] were unhappy about the changes. (EMPLOY)', 'He was [extremely] tired after the trip. (EXTREME)'], long=True, stage='Challenge'),
    rewrite('Rewrite with a different word class', 'Rewrite each sentence so that it keeps the same meaning, using a noun instead of the verb in italics.', [
        ('They <i>decided</i> to move abroad.', 'They made a decision to move abroad.'), ('He <i>succeeded</i> in the exam.', 'He was a success in the exam.'), ('She <i>differs</i> from her sister.', 'There is a difference between her and her sister.'),
        ('We <i>discussed</i> the plan.', 'We had a discussion about the plan.')], arrow=' →<br>'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Correct it.', [
        ('It was a very surprise party.', 'It was a surprise party / very surprising.'), ('She is very interested in the informations.', 'She is very interested in the information.'), ('He is a very responsable person.', 'He is a very responsible person.'), ('Unlucky, I lost my keys.', 'Unfortunately, I lost my keys.'),
        ('The difficults of the course are big.', 'The difficulties of the course are big.')], tip=TRAPS + 'Spanish endings differ: <i>-ción</i> = <i>-tion</i>, <i>-dad</i> = <i>-ty</i>, <i>-mente</i> = <i>-ly</i>. Watch irregular forms: <i>difficulty → difficulties</i>, <i>information</i> (uncountable).'),
    write('Use the word forms', 'Write 3 sentences using word forms from Exercise 3.', 3, '', 0),
])

# ------------------------------------------------------------------ 6.2
sheet(P + '02-grammar-collocations-phrasal-verbs', *MOD, 'Grammar / Lexis', 'Collocations &amp; Phrasal Verbs (B2)', 2, I, [
    match('Collocations', 'Draw a line from each verb to the noun it collocates with.', [
        ('make', 'a compromise'), ('reach', 'an agreement'), ('take', 'responsibility'), ('come to', 'an end'), ('make', 'an effort'), ('raise', 'awareness')], stage='Warm-up'),
    fill('Phrasal verbs', 'Complete with a phrasal verb from the box in the correct form.', [
        'The new law is expected to [bring about] significant changes to the industry.', 'I [came across] an old photo of my grandparents while cleaning the attic.', 'We can just about [get by] on this budget, but it is tight.', "I don't know how she [puts up with] his constant complaining.",
        'The meeting [came to] an end at five.', 'They [carried out] a survey last year.'], long=True, bank='bring about · came across · get by · puts up with · came to · carried out'),
    circle('Choose the correct collocation', None, [
        'We have to {do|make*} a decision.', 'They {made|reached*} an agreement.', 'She {took*|made} responsibility for the mistake.', 'He {did|made*} an effort to arrive on time.', 'The project {came|got} to an end.'.replace('{came|got}','{came*|got}'), 'We need to {raise*|lift} awareness of the problem.'], stage='Practice'),
    rewrite('Correct the mistake', 'Each sentence has one mistake. Rewrite it correctly.', [
        ('She made a compromise with the other department.', 'She reached a compromise with the other department.'), ('He made responsibility for the mistake.', 'He took responsibility for the mistake.'), ('The meeting made an end at 5 pm.', 'The meeting came to an end at 5 pm.'), ('I did a mistake in the report.', 'I made a mistake in the report.'),
        ('They did a decision yesterday.', 'They made a decision yesterday.')], arrow=' →<br>'),
    rewrite('Key-word transformation', KWR, [
        ('I found the photo by chance in the attic. (CAME)', 'I came across the photo in the attic.'), ("I can't tolerate the noise. (PUT)", "I can't put up with the noise."), ('The new law will cause big changes. (ABOUT)', 'The new law will bring about big changes.'), ('We managed to live on very little money. (BY)', 'We managed to get by on very little money.')], arrow=' →<br>', stage='Challenge'),
    match('Match the phrasal verb', 'Draw a line from each phrasal verb to its meaning.', [
        ('come across', 'find or meet by chance'), ('get by', 'manage with difficulty'), ('put up with', 'tolerate'), ('bring about', 'cause to happen'), ('carry out', 'perform / do'), ('fall out with', 'have an argument with')]),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Correct it.', [
        ('I made a question to the teacher.', 'I asked the teacher a question.'), ('She did an effort.', 'She made an effort.'), ('He made a photo of the sunset.', 'He took a photo of the sunset.'), ('We are in a good moment.', 'We are going through a good time.'), ('I have a doubt.', 'I am not sure. / I have a question.')],
            tip=TRAPS + 'Collocations do not translate word for word: <i>hacer una pregunta</i> = <i>ask a question</i>, <i>hacer una foto</i> = <i>take a photo</i>, <i>hacer un esfuerzo</i> = <i>make an effort</i>.'),
    write('Use the collocations', 'Write 3 sentences using collocations or phrasal verbs from this lesson.', 3, '', 0),
])

# ------------------------------------------------------------------ 6.3
sheet(P + '03-vocabulary-use-of-english-battery', *MOD, 'Use of English', 'Use of English Battery (FCE Parts 1–2)', 3,
      'This sheet is a mini-battery of the first two FCE Use of English tasks. Read the whole text first, then choose or write the missing words.', [
    circle('Part 1 — Multiple-choice cloze', 'Choose the word that best fits each gap.', [
        '(1) The company has {invest|invested*|investment|investing} a significant amount of money in research this year.', '(2) Despite the {large|enlarge|largely|enlargement*} — no: choose {large*|enlarge|largely|enlargement} investment, results have been slow to appear.'.replace('(2) Despite the {large|enlarge|largely|enlargement*} — no: choose ','(2) Despite the '),
        '(3) Results have been slow to {materialise*|materialisation|material|materially}.', '(4) Management remains {confident*|confidence|confidently|confide} that the strategy will eventually pay off.'], cols=1, stage='Warm-up'),
    fill('Part 2 — Open cloze', 'Write ONE word for each gap. No options this time.', [
        '(5) It is widely believed [that] regular exercise improves mental health as [well] as physical health.', '(6) Despite [their] busy schedules, many people manage to find time for a short walk each day.', '(7) [Even] though the benefits are well known, some people still struggle to build the habit.',
        '(8) The more you walk, the [better] you feel.', '(9) Regular exercise can help reduce stress, [which] improves sleep.', '(10) It is never [too] late to start.'], long=True),
    fill('Part 3 — Word formation', 'Use the word in capitals to form a word that fits the gap.', [
        'The [investigation] took several months. (INVESTIGATE)', 'She is a very [talented] musician. (TALENT)', 'The [arrival] of the train was delayed. (ARRIVE)', 'It was an [unforgettable] day. (FORGET)', 'They had a [heated] argument. (HEAT)', 'He was [absolutely] right. (ABSOLUTE)'], long=True, stage='Practice'),
    circle('Collocations (Part 1 style)', None, [
        'We need to {make|take*|do|have} a break.', 'She {brings|makes|does|plays*} an important role.', 'He {pays|gives|makes*|does} a mistake.'.replace('{pays|gives|makes*|does}','{pays|gives|makes*|does}'), 'The project {came|ended|took|fell*} through.', 'She {gave|made|took*|did} advantage of the sale.'.replace('{gave|made|took*|did}','{gave|made|took*|did}')]),
    rewrite('Key-word transformation', KWR, [
        ('I last saw her in June. (SINCE)', "I haven't seen her since June."), ('It was so hot that we stayed inside. (SUCH)', 'It was such a hot day that we stayed inside.'), ("They say he is the best player. (SAID)", 'He is said to be the best player.'), ("I'm sorry I didn't call you. (APOLOGISE)", "I apologise for not calling you.")], arrow=' →<br>', stage='Challenge'),
    wordsearch('Lexis word search', 'Find the words in the grid.', ['invest', 'confident', 'materialise', 'investigation', 'compromise', 'awareness', 'research', 'strategy'], size=14),
    cross('Lexis crossword', 'Complete the crossword.', [('COLLOCATION', 0, 0, 'A'), ('COMPROMISE', 0, 0, 'D'), ('LOGICAL', 0, 2, 'D'), ('OFFER', 0, 4, 'D'), ('ACHIEVE', 0, 6, 'D'), ('INSIST', 0, 8, 'D'), ('NEGOTIATE', 0, 10, 'D')],
          {'COLLOCATION': 'Words that usually go together.', 'COMPROMISE': 'An agreement where both sides give up something.', 'LOGICAL': 'Based on clear reasoning.', 'OFFER': 'Something you propose to give.', 'ACHIEVE': 'To succeed in doing something.', 'INSIST': 'To say firmly that something must happen.', 'NEGOTIATE': 'To discuss to reach an agreement.'}),
    write('Your use of English', 'Write 3 sentences using three words from the grid or crossword.', 3, '', 0),
])

# ------------------------------------------------------------------ 6.4
RT = reading("Reviewers were divided over the restaurant's new menu. Some praised the chef's meticulous attention to detail, describing each dish as a carefully considered creation rather than a simple meal. Others found the presentation somewhat pretentious, arguing that the elaborate plating distracted from the food's actual flavour.",
             "What both sides agreed on, however, was the exceptional quality of the ingredients — locally sourced, and evidently selected with genuine care. The service, too, received near-universal praise, described by one reviewer as \"unobtrusive yet attentive,\" striking a balance many restaurants fail to achieve.",
             "Whether the menu ultimately succeeds may come down to personal taste rather than any objective measure of quality. For diners seeking a memorable, considered experience, it seems likely to impress. For those who simply want a good meal without ceremony, it may feel, as one reviewer put it, \"more theatre than dinner.\"", head='A Restaurant Review')
sheet(P + '04-reading-precision-vocabulary', *MOD, 'Reading', 'Precision Vocabulary in Context', 4,
      'Read the review. Pay attention to the <strong>precise vocabulary</strong>: each adjective tells you the writer\'s attitude. Then answer the questions.', [
    rewrite('Vocabulary in context', 'Find a word or phrase in the text with the same meaning.', [
        ('Extremely careful and precise about details →', 'meticulous'), ('Trying too hard to seem impressive or sophisticated →', 'pretentious'), ('Not interfering or drawing attention to itself →', 'unobtrusive'), ('Obtained from nearby producers →', 'locally sourced'), ('Very good, unusual in quality →', 'exceptional')], arrow=' ', stage='Warm-up'),
    mcq('Choose the correct answer', 'Circle A, B, C or D.', [
        ('What did some reviewers find pretentious?', ['The ingredients', 'The presentation', 'The service', 'The price'], 1), ('What did both sides agree on?', ['The plating style', 'The quality of ingredients', 'The price', 'The location'], 1),
        ('According to the text, what does the final verdict likely depend on?', ["The chef's reputation", 'Personal taste', 'The price', "The restaurant's location"], 1), ('What does "more theatre than dinner" suggest?', ['The food is very cheap', 'The show matters more than the meal', 'The restaurant is a theatre', 'The service is slow'], 1)], cols=1, stage='Understanding'),
    tf('Right, Wrong or Doesn\'t say?', None, [
        ('All reviewers liked the presentation.', False, 'some found it pretentious'), ('The ingredients come from nearby.', True, None), ('The service was criticised.', False, 'it received near-universal praise'), ('The restaurant is expensive.', False, "doesn't say"),
        ('The chef is described as careful about details.', True, None)]),
    match('Precise adjectives', 'Draw a line from each adjective to its meaning.', [
        ('meticulous', 'extremely careful'), ('pretentious', 'showing off'), ('unobtrusive', 'not noticeable'), ('substantial', 'large in amount'), ('elaborate', 'complex and detailed'), ('attentive', 'paying close attention')], stage='Practice'),
    circle('Positive or negative?', 'Is the word positive (+) or negative (–)?', [
        'meticulous → {+*|–}', 'pretentious → {+|–*}', 'unobtrusive → {+*|–}', 'exceptional → {+*|–}', 'overpriced → {+|–*}', 'mediocre → {+|–*}'], cols=3),
    rewrite('Say it more precisely', 'Replace the underlined word with a more precise word from the text or from your lesson.', [
        ('The chef was very <u>careful</u> about every detail.', 'The chef was meticulous about every detail.'), ('The waiters were <u>quiet</u> and helpful.', 'The waiters were unobtrusive and helpful.'), ('The food was <u>very good</u>.', 'The food was exceptional.'),
        ('The plating looked <u>too fancy</u>.', 'The plating looked pretentious.')], arrow=' →<br>', stage='Challenge'),
    rewrite('Your view', 'Do you prefer elaborate, "theatrical" dining experiences, or simple ones? Why? Answer in 3–4 sentences.', [
        ('Your answer:', '')], arrow=' '),
    write('Write a short review', 'Write a short review (4–5 sentences) of a restaurant, film or book using at least three precise adjectives.', 5, '', 0),
], pre=RT)

# ------------------------------------------------------------------ 6.5
TASK = '<div class="reading-text"><p><strong>Task.</strong> An English-language website is collecting reviews from readers around the world. Write a review of a book, film or restaurant you have experienced recently, saying what you liked and disliked, and whether you would recommend it.</p><p>Write about 140–190 words.</p></div>'
sheet(P + '05-writing-review', *MOD, 'Writing', 'Writing a Review (FCE)', 5,
      'Today you write an FCE-style review. A review <strong>describes</strong>, <strong>evaluates</strong> and <strong>recommends</strong>. Use <strong>precise vocabulary</strong> and a lively but controlled style.', [
    match('Review structure', 'Draw a line from each part to its function.', [
        ('Introduction', 'say what you are reviewing and give a first impression'), ('Description', 'a brief description of the plot, food or place'), ('Evaluation', 'what you liked and disliked'), ('Recommendation', 'who would enjoy it and your final view')], stage='Warm-up'),
    fill('Precise adjectives', 'Replace each basic adjective with a more precise one from the box.', [
        'The attention to detail was very [meticulous] ("careful").', 'The music in the background was [unobtrusive] ("quiet and not distracting").', 'The portion size was [substantial] ("big").', 'The plot was [gripping] ("interesting").', 'The ending was [predictable] ("easy to guess").', 'The acting was [outstanding] ("very good").'], long=True,
         bank='meticulous · unobtrusive · substantial · gripping · predictable · outstanding'),
    rewrite('Recommend', 'Rewrite each sentence using a phrase for recommending.', [
        ('Go and see it.', 'I would thoroughly recommend it.'), ('Don\'t see it.', 'I would advise against seeing it.'), ('Children will like it.', 'It is bound to appeal to children.'), ('It is a bit boring.', 'It lacks excitement at times.')], arrow=' →<br>', stage='Practice'),
    circle('Choose the best phrase', None, [
        '{It was a gripping read from beginning to end*|It was very good}.', 'I {would not hesitate to recommend*|reckon you will like} it.', 'The only {drawback*|bad thing} is the price.', '{All in all*|In the end}, a rewarding experience.', 'It {falls short of*|is worse than} expectations.'], cols=1),
    rewrite('Plan your review', 'Make notes (words, not sentences).', [
        ('What are you reviewing?', ''), ('Brief description', ''), ('What did you like?', ''), ("What didn't you like?", ''), ('Would you recommend it? To whom?', '')], arrow=' ', stage='Challenge'),
    rewrite('Precise vocabulary', 'Before you write, note down four precise adjectives you will use.', [
        ('Adjectives:', '')], arrow=' '),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Correct it.', [
        ('The film is very recommendable.', 'The film is highly recommended / worth seeing.'), ('The film treats about a family.', 'The film is about a family.'), ('It has a lot of public.', 'It attracts a large audience.'), ('I recommend you to see it.', 'I recommend that you see it / seeing it.'),
        ('The argument is very good.', 'The plot is very good.')]),
    write('Write your review', 'Write your review for the task above (140–190 words), using precise vocabulary.', 14, '', 0),
], pre=TASK)

# ------------------------------------------------------------------ 6.6
sheet(P + '06-review-module-6', *MOD, 'General Review', 'Module 6 Review — Lexical Precision', 6,
      'This is the review of Module 6. It uses only lessons 6.1–6.5: word formation, collocations and phrasal verbs, Use of English and precise vocabulary.', [
    fill('Word formation cloze', 'Use the word in capitals to form a word that fits the gap.', [
        'She felt very [confident] before the exam. (CONFIDENCE)', 'The team showed great [patience] during the crisis. (PATIENT)', 'His explanation was [detailed] and easy to follow. (DETAIL)', 'The results were completely [unexpected]. (EXPECT)', 'The [government] announced a new plan. (GOVERN)'], long=True, stage='Word formation'),
    match('Vocabulary: collocations', 'Draw a line from each verb to the noun it collocates with.', [
        ('make', 'a compromise'), ('reach', 'an agreement'), ('take', 'responsibility'), ('come to', 'an end'), ('make', 'an effort'), ('raise', 'awareness')], stage='Collocations'),
    circle('Phrasal verbs', 'Choose the correct phrasal verb.', [
        'I {came across*|came after} an old letter.', 'We can just about {get by*|get on} on this salary.', "I can't {put up with*|put in} the noise.", 'The new law will {bring about*|bring in} big changes.', 'They {carried out*|carried on} a survey.']),
    mcq('Mini-reading', 'Read the text. Circle A, B or C.', [
        ('What is the chef known for?', ['Small portions and loud service', 'Substantial portions and unobtrusive service', 'Cheap prices'], 1), ('What do most critics agree on?', ['The food quality is excellent', 'The service is bad', 'The restaurant is too expensive'], 0), ('What do some critics think about his style?', ['It is a little pretentious', 'It is boring', 'It is too cheap'], 0)], cols=1, stage='Reading',
        pre=reading("Known for his substantial portions and unobtrusive service, the chef has built a loyal following. Some critics find his style a little pretentious, but most agree the quality of the food speaks for itself.", head='A meticulous chef')),
    rewrite('Key-word transformation', KWR, [
        ('I found the photo by chance. (CAME)', 'I came across the photo.'), ('I last saw him in 2019. (SINCE)', "I haven't seen him since 2019."), ('They say he is very talented. (SAID)', 'He is said to be very talented.')], arrow=' →<br>'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Correct it.', [
        ('She made a compromise with them.', 'She reached a compromise with them.'), ('I did an effort.', 'I made an effort.'), ('He made a photo of it.', 'He took a photo of it.'), ('It was a very surprise party.', 'It was a surprise party.')]),
    write('A short review', 'Write a short review (3–4 sentences) of a place you have visited recently, using at least two precise adjectives from this module.', 5, '', 0),
])
