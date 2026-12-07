import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../../scripts'))
from ws import *

I = "The exercises get harder step by step. Work through them in order, using only what you have learned in the lesson."
MOD = ('B2', 7, 'Exam Writing Mastery')
P = 'b2/m7/'
TRAPS = '<strong>Watch out!</strong> '
KWR = 'Rewrite the sentence so that it has a similar meaning to the first one. Use the word in capitals. Do not change the word.'

# ------------------------------------------------------------------ 7.1
sheet(P + '01-grammar-non-defining-relatives', *MOD, 'Grammar', 'Non-Defining Relative Clauses', 1, I, [
    rewrite('Add the commas', 'These sentences are missing commas around the non-defining relative clause. Rewrite them with the commas in the correct place.', [
        ('My brother who lives in Canada is visiting next month.', 'My brother, who lives in Canada, is visiting next month.'), ('The Eiffel Tower which was built in 1889 attracts millions of visitors.', 'The Eiffel Tower, which was built in 1889, attracts millions of visitors.'),
        ('Paris where I spent my twenties will always feel like home.', 'Paris, where I spent my twenties, will always feel like home.'), ('Her car which is red was stolen.', 'Her car, which is red, was stolen.')], arrow=' →<br>', stage='Warm-up',
            tip='<strong>Non-defining</strong> clauses add <em>extra</em> information, between commas, and <strong>cannot use that</strong>: <i>My sister, who lives in Rome, is a doctor.</i> We cannot omit the pronoun. <strong>which</strong> can refer to a whole clause: <i>He passed, which surprised everyone.</i>'),
    rewrite('Join the sentences', 'Join each pair using a non-defining relative clause with commas.', [
        ('My colleague has just been promoted. She has worked here for ten years.', 'My colleague, who has worked here for ten years, has just been promoted.'), ('The museum is closed on Mondays. It was built in the 19th century.', 'The museum, which was built in the 19th century, is closed on Mondays.'),
        ('My grandmother taught me to cook. She passed away last year.', 'My grandmother, who taught me to cook, passed away last year.'), ('The company is moving. Its offices are in the centre.', 'The company, whose offices are in the centre, is moving.')], arrow=' →<br>'),
    circle('Defining or non-defining?', 'Choose D (defining) or N (non-defining).', [
        'The man who lives next door is a doctor. → {D*|N}', 'My brother, who lives in Canada, is a doctor. → {D|N*}', 'Rome, which is the capital of Italy, is beautiful. → {D|N*}', 'The book that I bought is great. → {D*|N}', 'Mr Brown, whose son is my friend, called me. → {D|N*}'], cols=1, stage='Practice'),
    rewrite('Key-word transformation', KWR, [
        ('My teacher is very kind. She lives in London. (WHO)', 'My teacher, who lives in London, is very kind.'), ('I visited Madrid. I was born there. (WHERE)', 'I visited Madrid, where I was born.'), ('He failed the test. That surprised everyone. (WHICH)', 'He failed the test, which surprised everyone.'), ('Her novel won a prize. Its plot is complex. (WHOSE)', 'Her novel, whose plot is complex, won a prize.')], arrow=' →<br>', stage='Challenge'),
    rewrite('Correct the mistake', 'Each sentence has one mistake. Rewrite it correctly.', [
        ('My sister, that lives in Rome, is coming to visit.', 'My sister, who lives in Rome, is coming to visit.'), ('This restaurant which I mentioned before is fantastic. (non-defining)', 'This restaurant, which I mentioned before, is fantastic.'), ('Paris, where I live there, is lovely.', 'Paris, where I live, is lovely.'),
        ('My boss, he is very kind, lives nearby.', 'My boss, who is very kind, lives nearby.'), ('The film, I liked it, won an Oscar.', 'The film, which I liked, won an Oscar.')], arrow=' →<br>'),
    cloze('Complete with a relative pronoun', 'Complete the text with <i>who, which, where</i> or <i>whose</i>.', [
        'My grandmother, [who] is ninety, still lives in the village [where] she was born. Her house, [which] was built in 1920, has a beautiful garden. She often mentions her husband, [whose] work as a carpenter filled the house with furniture.']),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Correct it.', [
        ('My mother, that is a nurse, works nights.', 'My mother, who is a nurse, works nights.'), ('The film I saw it was boring.', 'The film I saw was boring.'), ('Madrid, that is the capital, is big.', 'Madrid, which is the capital, is big.'), ('The man, whom he spoke, was rude.', 'The man to whom he spoke was rude.'),
        ('He came late, that annoyed me.', 'He came late, which annoyed me.')], tip=TRAPS + 'Never <i>that</i> after a comma. Do not repeat the object (<i>the film I saw it</i> ✗). Use <i>which</i> for a whole clause (<i>lo cual</i>).'),
    write('Add extra information', 'Write 3 sentences about people or places you know, adding extra (non-essential) information with a non-defining relative clause.', 4, '', 0),
])

# ------------------------------------------------------------------ 7.2
sheet(P + '02-grammar-inversion', *MOD, 'Grammar', 'Inversion for Emphasis', 2, I, [
    rewrite('Rewrite using inversion', 'Rewrite each sentence starting with the negative or limiting adverb given, using inversion (auxiliary before subject).', [
        ('I have never seen such a beautiful sunset. (Never)', 'Never have I seen such a beautiful sunset.'), ('She rarely complains about her job. (Rarely)', 'Rarely does she complain about her job.'), ('He had no sooner sat down than the phone rang. (No sooner)', 'No sooner had he sat down than the phone rang.'),
        ("He didn't just apologise; he also brought flowers. (Not only)", 'Not only did he apologise, but he also brought flowers.'), ('I have seldom met such a kind person. (Seldom)', 'Seldom have I met such a kind person.')], arrow=' →<br>', stage='Warm-up',
            tip='<strong>Inversion</strong> = auxiliary + subject after a negative / limiting adverb: <i>Never have I…, Rarely does she…, Not only did he…, No sooner had we… than…, Hardly had they… when…, Little did he know…</i>'),
    fill('Complete with the inverted form', 'Complete with the correct inverted form of the verb in brackets.', [
        'Never before [have I seen] (I / see) such dedication.', 'Rarely [do we have] (we / have) the chance to travel like this.', 'Not only [did she win] (she / win) the race, but she also broke the record.', 'Hardly [had they arrived] (they / arrive) when the storm started.',
        'Little [did he know] (he / know) that it was a trap.', 'No sooner [had we sat down] (we / sit down) than the film began.'], long=True),
    circle('Choose the correct form', None, [
        'Never {I have felt|have I felt*} so proud.', 'Rarely {he speaks|does he speak*} about his childhood.', 'Not only {did she sing*|she sang}, but she also danced.', 'No sooner had he left {than*|when} it started to rain.', 'Hardly had she sat down {when*|than} the phone rang.', 'Little {she knew|did she know*} about the surprise.'], stage='Practice'),
    rewrite('Correct the mistake', 'Each sentence has one mistake. Rewrite it correctly.', [
        ('Never I have felt so proud.', 'Never have I felt so proud.'), ('Rarely he speaks about his childhood.', 'Rarely does he speak about his childhood.'), ('Not only she won, but she also set a record.', 'Not only did she win, but she also set a record.'), ('Hardly she had left when it rained.', 'Hardly had she left when it rained.'),
        ('Seldom I go to the cinema.', 'Seldom do I go to the cinema.')], arrow=' →<br>'),
    rewrite('Key-word transformation', KWR, [
        ('I had no sooner arrived than it began to rain. (SOONER)', 'No sooner had I arrived than it began to rain.'), ('She had hardly started when the lights went out. (HARDLY)', 'Hardly had she started when the lights went out.'), ('I have never eaten such a delicious cake. (NEVER)', 'Never have I eaten such a delicious cake.'),
        ('She not only sings; she also writes songs. (ONLY)', 'Not only does she sing, but she also writes songs.')], arrow=' →<br>', stage='Challenge'),
    rewrite('Improve the sentence', 'Make each sentence more emphatic using inversion.', [
        ('I rarely stay up late.', 'Rarely do I stay up late.'), ('We didn\'t only lose; we also lost badly.', 'Not only did we lose, but we also lost badly.'), ('I had barely closed my eyes when the alarm rang.', 'Barely had I closed my eyes when the alarm rang.'), ('You must under no circumstances open it.', 'Under no circumstances must you open it.')], arrow=' →<br>'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Correct it.', [
        ('Never I have seen it.', 'Never have I seen it.'), ('Not only she is smart, but also kind.', 'Not only is she smart, but she is also kind.'), ('Rarely I go out.', 'Rarely do I go out.'), ('No sooner I arrived than it rained.', 'No sooner had I arrived than it rained.'), ('Hardly he arrived, the party began.', 'Hardly had he arrived when the party began.')],
            tip=TRAPS + 'Spanish keeps the order (<i>Nunca he visto…</i>). English <strong>inverts</strong> the auxiliary and subject: <i>Never <strong>have I</strong> seen…</i>. Do not forget <i>do / does / did</i> when there is no auxiliary.'),
    write('Add emphasis', 'Write 3 sentences about your own experiences, using inversion with <i>Never, Rarely, Not only, No sooner</i> or <i>Hardly</i>.', 4, '', 0),
])

# ------------------------------------------------------------------ 7.3
sheet(P + '03-vocabulary-integrated-review', *MOD, 'Vocabulary', 'Integrated Vocabulary Review', 3, I, [
    match('Word and topic', 'Draw a line from each word to its module topic.', [
        ('flashback', 'Narrative (M1)'), ('breakthrough', 'Science & society (M2)'), ('in hindsight', 'Regret & hypothesis (M3)'), ('spokesperson', 'News & services (M4)'), ('refute', 'Debate (M5)'), ('meticulous', 'Precision (M6)')], stage='Warm-up'),
    fill('Gap-fill review', 'Complete with a word from Exercise 1.', [
        'The scene shifted suddenly to a [flashback] of her childhood.', 'Scientists announced a major [breakthrough] in cancer treatment.', '[In hindsight], I should have taken that job.', "The company's [spokesperson] refused to comment on the rumours.", 'She tried to [refute] the claim with clear evidence.',
        'The chef was [meticulous] about every detail.'], long=True, bank='flashback · breakthrough · In hindsight · spokesperson · refute · meticulous'),
    grid('Word building review', 'Complete the table with the missing forms.', ['Verb', 'Noun', 'Adjective'], [
        ['succeed', '', ''], ['differ', '', ''], ['act', '', ''], ['create', '', ''], ['', 'decision', '']],
         ['succeed → success → successful', 'differ → difference → different', 'act → action → active', 'create → creation → creative', 'decide → decision → decisive'], 5, stage='Practice'),
    wordsearch('Review word search', 'Find the words in the grid.', ['flashback', 'breakthrough', 'spokesperson', 'refute', 'meticulous', 'compromise', 'hindsight', 'merger'], size=15),
    cross('Review crossword', 'Complete the crossword.', [('FLASHBACK', 0, 0, 'A'), ('FUNDING', 0, 0, 'D'), ('ACCUSE', 0, 2, 'D'), ('HINDSIGHT', 0, 4, 'D'), ('ADMIT', 0, 6, 'D'), ('KNOWLEDGE', 0, 8, 'D')],
          {'FLASHBACK': 'A scene that jumps to an earlier time.', 'FUNDING': 'Money given for a project.', 'ACCUSE': 'To say someone has done something wrong.', 'HINDSIGHT': 'Understanding something after it happened.', 'ADMIT': 'To say that something is true, often unwillingly.', 'KNOWLEDGE': 'What you know and understand.'}, stage='Challenge'),
    circle('Odd one out', None, [
        '{flashback|plot twist|cliffhanger|funding*}', '{refute|concede|contend|outsource*}', '{meticulous|pretentious|unobtrusive|merger*}', '{in hindsight|looking back|second thoughts|ethical*}', '{spokesperson|press release|maintenance|climax*}'], sep=' — '),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Correct it.', [
        ('The film has a good argument.', 'The film has a good plot.'), ('They made an experiment.', 'They did an experiment.'), ('She is very responsable.', 'She is very responsible.'), ('I assisted to the conference.', 'I attended the conference.'), ('The news are interesting.', 'The news is interesting.')]),
    write('Personal review', 'Which topic from B2 did you find most challenging? Why? Write 4–5 sentences using at least four words from this sheet.', 5, '', 0),
])

# ------------------------------------------------------------------ 7.4
RT = reading("When the founder of the small design studio announced her sudden departure, no one expected the quiet, unassuming junior designer to be asked to take over. Maya had never sought a leadership role; if anything, she had spent years actively avoiding attention, content to let her work speak for itself while others took the credit in meetings.",
             "Her first instinct was to refuse. She had watched enough confident, charismatic leaders come and go to believe that leadership required a personality she simply didn't have. Not only did she doubt her own abilities, but she also worried the rest of the team, many of whom had worked there far longer than she had, would resent being managed by someone so junior.",
             "What changed her mind, in the end, was a conversation with a former mentor, who pointed out that the studio's culture — one built on careful, meticulous craftsmanship rather than loud self-promotion — was exactly what Maya represented. Rarely had the mentor seen someone so aligned with a company's actual values, even if Maya herself couldn't see it.",
             "Two years on, the studio has grown considerably, and several former sceptics now credit Maya's quiet, collaborative style with creating an environment where people feel genuinely comfortable contributing ideas — a stark contrast to the more theatrical leadership the studio had known before.", head='The Reluctant Leader')
sheet(P + '04-reading-fce-length-text', *MOD, 'Reading', 'The Reluctant Leader', 4,
      'Read the long text, as in FCE Reading Part 5. Read the questions first, then read the text and underline the sentences that give each answer.', [
    mcq('Reading Part 5 — questions 1–4', 'Circle A, B, C or D.', [
        ('How did Maya typically behave before becoming a leader?', ['She sought attention constantly', 'She avoided attention', 'She often argued in meetings', 'She rarely worked hard'], 1), ('Why did Maya initially want to refuse the role?', ["She didn't like the studio", "She doubted she had the right personality and worried about the team's reaction", 'She wanted more money', 'She was planning to leave the company'], 1),
        ('According to the mentor, what did the studio\'s culture value?', ['Loud self-promotion', 'Careful, meticulous craftsmanship', 'Fast results above all', 'Strict hierarchy'], 1), ('What does the final paragraph suggest about the studio now?', ['It has struggled since Maya took over', 'People feel more comfortable contributing ideas', 'It has returned to its old leadership style', 'Maya has since left the company'], 1)], cols=1, stage='Exam questions'),
    rewrite('Find the grammar', 'Find and copy from the text one example of inversion and one non-defining relative clause.', [
        ('Inversion:', 'e.g. "Not only did she doubt her own abilities" / "Rarely had the mentor seen someone…"'), ('Non-defining relative clause:', 'e.g. "many of whom had worked there far longer than she had" / "a former mentor, who pointed out…"')], arrow=' → '),
    rewrite('Vocabulary in context', 'Find a word or phrase in the text with the same meaning.', [
        ('not wanting to draw attention to oneself →', 'unassuming'), ('people who doubt that something will succeed →', 'sceptics'), ('a strong difference →', 'a stark contrast'), ('give someone the praise for something →', 'credit'), ('attractive and persuasive →', 'charismatic')], arrow=' ', stage='Practice'),
    tf('Right, Wrong or Doesn\'t say?', None, [
        ('Maya had always wanted to lead.', False, 'she never sought a leadership role'), ('The team members were all younger than Maya.', False, 'many had worked there longer'), ('The mentor admired loud self-promotion.', False, 'the culture valued meticulous craftsmanship'),
        ('Maya now works at a different studio.', False, "doesn't say"), ('The studio has grown since she took over.', True, None)]),
    match('Reference', 'Draw a line from each word or phrase to what it refers to.', [
        ('"it" (in "couldn\'t see it")', 'how well she fitted the studio\'s values'), ('"one" (in "one built on careful…")', 'the studio\'s culture'), ('"whom" (in "many of whom")', 'the rest of the team'), ('"her" (in "her sudden departure")', 'the founder')]),
    fill('Language from the text', 'Complete with the correct form.', [
        'Not only [did she doubt] (she / doubt) her abilities, but she also worried about the team.', 'Rarely [had the mentor seen] (the mentor / see) someone so aligned with the values.', 'Maya, [who] had never sought a leadership role, accepted the job.', 'The studio, [which] has grown considerably, is now thriving.'], long=True, stage='Challenge'),
    rewrite('Your view', 'What qualities make a good leader? Do you agree that a quiet leader can be as effective as a charismatic one? Write 4–5 sentences.', [
        ('Your answer:', '')], arrow=' '),
    write('Continue the text', 'Write 4–5 sentences about what Maya did in her first year as leader. Use at least one inversion or non-defining relative clause.', 5, '', 0),
], pre=RT)

# ------------------------------------------------------------------ 7.5
TASK = '<div class="reading-text"><p><strong>FCE Writing Part 2 — choose ONE task. Write about 140–190 words.</strong></p><p><strong>Option A — Essay:</strong> <em>"Working from home benefits both employees and employers."</em> To what extent do you agree?</p><p><strong>Option B — Report:</strong> Your manager has asked you to write a report on how staff wellbeing could be improved at work, with recommendations.</p><p><strong>Option C — Review:</strong> Write a review of a course, app or service you have used, for an international website.</p><p><strong>Option D — Formal letter:</strong> Write a letter of complaint to a company about a product or service that did not meet your expectations.</p></div>'
sheet(P + '05-writing-guided-fce-choice', *MOD, 'Writing', 'Guided FCE Writing — Choose Your Task', 5,
      'In FCE Writing Part 2 you choose <strong>one task</strong> from several. Think about <strong>format, register and structure</strong> before you choose. Then plan and write 140–190 words.', [
    match('Task type and key feature', 'Draw a line from each task type to its key feature.', [
        ('Essay', 'Gives balanced arguments and a personal conclusion.'), ('Report', 'Uses headings and makes recommendations.'), ('Review', 'Gives an opinion on quality and says if you would recommend it.'), ('Formal letter', 'States the problem clearly and requests a solution.')], stage='Warm-up'),
    match('Phrases for each text', 'Draw a line from each phrase to the task type.', [
        ('To what extent…', 'essay'), ('The purpose of this report is to…', 'report'), ('I would thoroughly recommend…', 'review'), ('I am writing to complain about…', 'formal letter'), ('I look forward to hearing from you.', 'formal letter'), ('It is recommended that…', 'report')]),
    circle('Choose the correct register', 'Formal or informal? Choose the more appropriate option.', [
        'I am writing {to express my dissatisfaction*|because I am really annoyed} with…', '{I would be grateful if you could*|Can you} refund my money.', '{It is widely believed that*|Everybody thinks that} remote work is better.', '{Furthermore*|Plus}, there are drawbacks.', '{Yours faithfully*|Cheers}'], cols=1, stage='Practice'),
    rewrite('Make it formal', 'Rewrite each sentence in a more formal register.', [
        ("I'm writing because the product broke.", 'I am writing to complain about a faulty product.'), ('Can you give me my money back?', 'I would appreciate a full refund.'), ('Working from home is great, but not for everyone.', 'Working from home has clear benefits; however, it is not suitable for everyone.'), ('The staff were rude.', 'The staff behaved in an unprofessional manner.')], arrow=' →<br>'),
    rewrite('Plan your chosen task', 'Which option did you choose? Make notes (words, not sentences).', [
        ('Option chosen:', ''), ('Main point 1:', ''), ('Main point 2:', ''), ('Conclusion / recommendation:', '')], arrow=' ', stage='Challenge'),
    rewrite('Language to include', 'Note down the grammar you will use: one passive, one conditional, one relative clause or inversion.', [
        ('Passive:', ''), ('Conditional:', ''), ('Relative clause / inversion:', '')], arrow=' '),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Correct it.', [
        ('Dear Sir, I write to you for to complain.', 'Dear Sir or Madam, I am writing to complain.'), ('Without more delay, I want a solution.', 'I would appreciate a prompt solution.'), ('I am agree that remote work is good.', 'I agree that remote work is good.'), ('Yours sincerely, (to Sir or Madam)', 'Yours faithfully,')]),
    write('Write your text', 'Write your text for the task you chose, using the appropriate format, register and structure (140–190 words).', 14, '', 0),
], pre=TASK)

# ------------------------------------------------------------------ 7.6 FCE checkpoint
RTK = reading("Few people would have bet on the small family bakery surviving its first year, let alone thriving twenty years later. When a large supermarket chain opened nearby, offering bread at half the price, most assumed the bakery would soon close. Not only did it survive, but it went on to open two more branches within a decade.",
              "In hindsight, the owner admits the supermarket's arrival was the best thing that could have happened. Forced to compete on something other than price, the bakery doubled down on quality, meticulous craftsmanship, and personal service — qualities the supermarket, for all its convenience, simply couldn't replicate.",
              "Regular customers, many of whom had shopped there since childhood, stood by the bakery throughout the difficult years. Critics who once dismissed the business as old-fashioned now concede it was ahead of its time, having built exactly the kind of loyal, community-focused following that larger companies now spend fortunes trying to manufacture.", head='The Comeback')
sheet(P + '06-review-module-7-checkpoint-b2', *MOD, 'B2 Checkpoint', 'B2 Checkpoint — FCE-style Review', 6,
      'This is the <strong>B2 Checkpoint</strong>, in the style of the Cambridge FCE (B2 First). It covers the whole level. Do it in one go, without the lessons, under exam conditions if you can.', [
    circle('Part 1 — Multiple-choice cloze', 'Choose the correct word for each gap.', [
        '(1) By the time she retired, she {has worked|had worked*|will have worked} at the company for over thirty years.', '(2) When she started, she {has|had*|was} never imagined she would stay so long.', '(3) If she {has|had*|would} chosen a different career, her life would have been completely different.',
        '(4) She sometimes {wishes*|wished|is wishing} she had travelled more when she was younger.', '(5) It {says|is said*|said} that she never missed a single day of work in three decades — an extraordinary record.', '(6) She {says|is said*|said} to have inspired an entire generation of younger colleagues.',
        '(7) Not only {did she*|she did|has she} mentor dozens of employees, but she also transformed the company culture.', '(8) Her legacy, {who|which*|whose} colleagues still discuss today, will not be forgotten.', '(9) Rarely {have we seen*|we have seen|we saw} such a widely respected leader.',
        '(10) By next year, the company {will launch|will have launched*|launches} a scholarship in her name.'], cols=1, stage='Use of English'),
    match('Part 2 — Vocabulary', 'Draw a line from each word to its definition.', [
        ('flashback', 'A scene that jumps back to an earlier time.'), ('breakthrough', 'A major discovery or advance.'), ('in hindsight', 'Considering something now, after it happened.'), ('spokesperson', 'Someone who speaks officially for an organisation.'),
        ('refute', 'To prove an argument wrong.'), ('meticulous', 'Extremely careful and precise.'), ('compromise', 'An agreement where each side gives something up.'), ('unobtrusive', 'Not drawing attention to itself.')], stage='Vocabulary'),
    mcq('Part 3 — Reading', 'Read the text. Circle A, B, C or D.', [
        ('What did most people expect would happen to the bakery?', ['It would grow quickly', 'It would close', 'It would merge with the supermarket', 'It would move location'], 1), ("How does the owner now view the supermarket's arrival?", ['As a disaster', 'As the best thing that happened', 'As irrelevant', 'As something they still regret'], 1),
        ('What did the bakery focus on instead of price?', ['Advertising', 'Quality, craftsmanship and service', 'Opening more branches quickly', 'Lowering costs further'], 1), ('What do critics now concede about the bakery?', ['It was always going to fail', 'It was ahead of its time', 'It copied the supermarket', 'It was just lucky'], 1)], cols=1, stage='Reading', pre=RTK),
    rewrite('Part 4 — Key-word transformations', KWR, [
        ('I last saw him in 2019. (SINCE)', "I haven't seen him since 2019."), ('People say she is the best candidate. (SAID)', 'She is said to be the best candidate.'), ("I didn't study, so I failed. (HAD)", "If I had studied, I wouldn't have failed."), ('He said he had not taken the money. (DENIED)', 'He denied taking the money.'),
        ('She has never been so happy. (NEVER)', 'Never has she been so happy.'), ("It's a pity I'm not taller. (WISH)", 'I wish I were taller.')], arrow=' →<br>', stage='Mixed review'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Correct it.', [
        ('If I would have known, I would have helped.', 'If I had known, I would have helped.'), ('He suggested to go home.', 'He suggested going home.'), ('She insisted in paying.', 'She insisted on paying.'), ('The house is building now.', 'The house is being built now.'), ('My sister, that lives in Rome, is a doctor.', 'My sister, who lives in Rome, is a doctor.'),
        ('Never I have seen it.', 'Never have I seen it.')]),
    fill('Verbs in context', 'Complete with the correct form of the verb in brackets.', [
        'By 2040, scientists [will have discovered] (discover) a cure.', 'She must [have forgotten] (forget) the keys.', 'I wish I [had studied] (study) harder at school.', 'It [is said] (say) that the company will merge.', 'Not only [did he apologise] (he / apologise), but he also brought flowers.', 'I had my car [serviced] (service) yesterday.'], long=True),
    write('Part 5 — Writing: choose ONE task', 'Option A — Essay: <i>"Small, traditional businesses cannot survive in a world of large chains and online shopping."</i> To what extent do you agree? Option B — Review: Write a review of a small, independent business you know well. Write about 140–190 words, using a range of the grammar and vocabulary from this level.', 14, '', 0),
])
