import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../../scripts'))
from ws import *

I = "The exercises get harder step by step. Do them <strong>without</strong> looking at the lesson, then check the answer key and write your score in each box."
MOD = ('B1', 4, "Other People’s Words")
P = 'b1/m4/'
TRAPS = '<strong>Watch out!</strong> '

# ------------------------------------------------------------------ 4.1
sheet(P + '01-grammar-reported-statements-questions', *MOD, 'Grammar', 'Reported Statements &amp; Questions', 1, I, [
    rewrite('Report the statements', 'Rewrite each sentence in reported speech. Remember to shift the tense back.', [
        ('"I\'m tired," she said.', 'She said (that) she was tired.'), ('"We watched a film last night," they said.', 'They said (that) they had watched a film the night before.'), ('"I\'ll call you tomorrow," he said.', 'He said (that) he would call me the next day.'),
        ('"I\'ve finished my homework," she said.', 'She said (that) she had finished her homework.'), ('"I can swim," he said.', 'He said (that) he could swim.')], arrow=' →<br>', stage='Warm-up',
            tip='<strong>Backshift:</strong> am/is → was · do → did · did / have done → had done · will → would · can → could. Questions keep statement order: <i>He asked where I lived.</i>'),
    rewrite('Report the questions', 'Rewrite each question in reported speech (statement word order, no <i>do / does / did</i>).', [
        ('"Where do you live?" he asked.', 'He asked me where I lived.'), ('"Are you coming to the party?" she asked.', 'She asked me if/whether I was coming to the party.'), ('"What time does the train leave?" they asked.', 'They asked what time the train left.'),
        ('"Have you seen my keys?" he asked.', 'He asked me if/whether I had seen his keys.'), ('"Why did you leave?" she asked.', 'She asked me why I had left.')], arrow=' →<br>'),
    match('Time and place changes', 'Draw a line from each direct-speech word to its reported form.', [
        ('today', 'that day'), ('tomorrow', 'the next day / the following day'), ('yesterday', 'the day before / the previous day'), ('here', 'there'), ('this week', 'that week'), ('now', 'then'), ('next month', 'the following month')], stage='Practice'),
    circle('Choose the correct form', None, [
        'She said she {is|was*} very busy.', 'He asked me where {I lived*|did I live}.', 'They said they {will|would*} come.', 'She asked {if I was*|if was I} ready.', 'He told me that he {has finished|had finished*} his work.', 'I asked her what time {did the film start|the film started*}.']),
    fill('Complete the reported speech', 'Complete with the correct reported form.', [
        '"I\'m busy today," she said. → She said she [was] busy [that day].', '"Did you call me yesterday?" he asked. → He asked me if I [had called] him [the day before].', '"We\'ll help you," they said. → They said they [would] help me.',
        '"Where is the station?" she asked. → She asked where the station [was].'], long=True, stage='Challenge'),
    rewrite('Direct speech', 'Write the direct speech for each sentence.', [
        ('He said he was hungry.', '"I am hungry," he said.'), ('She asked me where I was going.', '"Where are you going?" she asked.'), ('They said they had never been to Rome.', '"We have never been to Rome," they said.'),
        ('He asked if I could help him.', '"Can you help me?" he asked.')], arrow=' →<br>'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('She said me she was tired.', 'She told me she was tired.'), ('He asked me where did I live.', 'He asked me where I lived.'), ('She asked me that if I was coming.', 'She asked me if I was coming.'), ('He said that he will come the next day.', 'He said that he would come the next day.'),
        ('They asked me what was my name.', 'They asked me what my name was.'), ('She told that she was ill.', 'She said (that) she was ill.')], tip=TRAPS + 'No question word order in reported questions (<i>where I lived</i>, not <i>where did I live</i>). <i>If / whether</i> for yes/no questions. Remember: <i>told me</i>, <i>said (to me)</i>.'),
    write('Report a conversation', 'Write 3 sentences reporting something a friend recently told you. Check the tense shift.', 3,
          "My friend told me that she had found a new job. I asked her if she was happy and she said she was really excited. She also told me she would start the next Monday.", 8),
], cando=['I can report statements with backshift.', 'I can report questions with the correct word order.', 'I can change time and place words.'])

# ------------------------------------------------------------------ 4.2
sheet(P + '02-grammar-reported-commands-say-tell', *MOD, 'Grammar', 'Reported Commands &amp; Requests, say vs tell', 2, I, [
    rewrite('Report the commands', 'Rewrite each command using <i>tell / ask + object + (not) to + infinitive</i>.', [
        ('"Close the door," she said to him.', 'She told him to close the door.'), ('"Don\'t be late," my mother said to me.', 'My mother told me not to be late.'), ('"Could you help me, please?" she said to them.', 'She asked them to help her.'),
        ('"Please don\'t touch that," he said to the child.', 'He asked the child not to touch that.'), ('"Sit down," the teacher said to the students.', 'The teacher told the students to sit down.')], arrow=' →<br>', stage='Warm-up',
            tip='<strong>Orders:</strong> <i>tell + person + to + verb</i> (<i>not to</i> for negatives). <strong>Requests:</strong> <i>ask + person + to + verb</i>. <strong>say</strong> + (that) clause; <strong>tell</strong> + person.'),
    circle('say or tell?', 'Choose the correct verb.', [
        'She {said|told*} me she was busy.', "He didn't {say*|tell} anything about the meeting.", 'Can you {say|tell*} me the truth?', 'They {said*|told} "good luck" before the exam.', 'She {said|told*} us a secret.', 'He {said*|told} that he was ill.'], stage='Practice'),
    match('Direct → reported', 'Draw a line from each direct sentence to its reported version.', [
        ('"Be quiet!"', 'He told us to be quiet.'), ('"Please wait here."', 'She asked me to wait there.'), ('"Don\'t park here."', 'The policeman told him not to park there.'), ('"Could you open the window?"', 'She asked him to open the window.'),
        ('"Don\'t forget your keys."', 'He told me not to forget my keys.')]),
    rewrite('Correct the mistake', 'Each sentence has one mistake. Write the correct sentence.', [
        ('She said me she was tired.', 'She told me she was tired.'), ('He told that he would come.', 'He said that he would come.'), ('She told to me to wait outside.', 'She told me to wait outside.'), ('He asked me close the door.', 'He asked me to close the door.'),
        ("She told me don't be late.", 'She told me not to be late.')], arrow=' →<br>'),
    fill('Complete the sentences', 'Complete with <i>told, said, asked</i> or <i>to</i>.', [
        'The teacher [told] us to open our books.', 'My boss [asked] me to send the report.', 'She [said] that she was ready.', 'He [told] me [not] to worry.', 'They [asked] us [to] be quiet.', 'He [said] hello to everyone.'], stage='Challenge', cols=1),
    order('Order the words', None, [
        ('me / not / told / He / to / worry', 'He told me not to worry.'), ('asked / She / to / him / the / close / window', 'She asked him to close the window.'), ('said / She / was / that / she / happy', 'She said that she was happy.'),
        ('us / The / told / to / teacher / listen', 'The teacher told us to listen.'), ('not / to / He / me / asked / shout', 'He asked me not to shout.')]),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('He told me that I close the window.', 'He told me to close the window.'), ('She asked me that I help her.', 'She asked me to help her.'), ('He said to me to come.', 'He told me to come.'), ("She told me to don't go.", 'She told me not to go.'),
        ('I said him the truth.', 'I told him the truth.'), ("He asked me for to leave.", 'He asked me to leave.')], tip=TRAPS + 'Spanish <i>me dijo que cerrara</i> (subjunctive) = English <i>told me <strong>to close</strong></i>. No <i>that</i> + subject after <i>tell / ask</i> for commands.'),
    write('Report instructions', 'Write 3 sentences reporting instructions a teacher or boss has given you.', 3,
          "My teacher told us to hand in the essay on Friday. She asked us not to use our phones. She also told me to rewrite the introduction.", 8),
], cando=['I can report orders and requests.', 'I can use <i>say</i> and <i>tell</i> correctly.', 'I can report negative instructions.'])

# ------------------------------------------------------------------ 4.3
sheet(P + '03-vocabulary-media-communication', *MOD, 'Vocabulary', 'Media &amp; Communication', 3, I, [
    match('Reporting verbs', 'Draw a line from each verb to its meaning.', [
        ('claim', 'To say something is true, without full proof.'), ('mention', 'To say something briefly, without much detail.'), ('deny', 'To say something is not true.'), ('complain', 'To express dissatisfaction about something.'),
        ('admit', 'To say that you did something wrong.'), ('promise', 'To say you will definitely do something.')], stage='Warm-up'),
    rewrite('A more precise verb', 'Rewrite each sentence using a verb from Exercise 1 instead of <i>said</i>.', [
        ("He said he didn't take the money.", "He denied taking the money."), ('She said the food was cold, in an unhappy way.', 'She complained about the cold food.'), ('The company said their product was the best on the market.', 'The company claimed their product was the best.'),
        ('He said "OK, I broke the window."', 'He admitted breaking the window.'), ('She said she would definitely come.', 'She promised to come.')], arrow=' →<br>'),
    fill('Media vocabulary', 'Complete with a word from the box.', [
        'A [journalist] writes news stories for a newspaper or website.', 'The [headline] of the article was very dramatic.', 'The news programme is going to [broadcast] live from the city centre.', 'The reporter conducted an [interview] with the mayor.',
        'I read the news on my phone: it is an [online] newspaper.', 'The film got terrible [reviews].'], long=True, bank='journalist · headline · broadcast · interview · online · reviews', stage='Practice'),
    wordsearch('Media word search', 'Find the words in the grid.', ['journalist', 'headline', 'article', 'interview', 'channel', 'report', 'source', 'editor'], size=13),
    cross('Media crossword', 'Complete the crossword.', [('BROADCAST', 0, 0, 'A'), ('BLOG', 0, 0, 'D'), ('OPINION', 0, 2, 'D'), ('DENY', 0, 4, 'D'), ('ARTICLE', 0, 6, 'D'), ('TELL', 0, 8, 'D')],
          {'BROADCAST': 'To send a programme on TV or radio.', 'BLOG': 'A personal website where people write regularly.', 'OPINION': 'What you think about something.', 'DENY': 'To say something is not true.', 'ARTICLE': 'A piece of writing in a newspaper.', 'TELL': 'To give information to someone: ___ me the news.'}, stage='Challenge'),
    circle('Odd one out', None, [
        '{claim|deny|admit|broadcast*}', '{journalist|editor|reporter|headline*}', '{newspaper|magazine|website|interview*}', '{complain|mention|suggest|photograph*}', '{headline|article|review|promise*}'], sep=' — '),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('He denied to take the money.', 'He denied taking the money.'), ('She admitted to have lied.', 'She admitted lying.'), ('The actual news are bad.', 'The news is bad.'), ('I read it in the press.', 'I read it in the newspaper / news.'),
        ('He suggested me to leave.', 'He suggested that I leave / suggested leaving.'), ('She complained for the food.', 'She complained about the food.')], tip=TRAPS + '<i>news</i> is uncountable (<i>The news is…</i>). <i>deny / admit / suggest</i> + <strong>-ing</strong>. Spanish <i>actual</i> = English <i>current / latest</i> (not <i>actual</i>).'),
    write('In the news', 'What is a news story you remember well? What happened? Write 4–5 sentences using at least two reporting verbs.', 5,
          "I remember a story about a boy who found a wallet. The journalist said that he took it to the police. The boy denied wanting a reward. His mother claimed he had always been honest. The headline was 'Honest boy makes the news'.", 8),
], cando=['I can use reporting verbs for precision.', 'I can use media vocabulary.', 'I can tell a news story.'])

# ------------------------------------------------------------------ 4.4
RT = reading("<strong>Journalist:</strong> You invented a water-saving device at just 16. What gave you the idea?", "<strong>Amina:</strong> I noticed my grandmother wasted a lot of water while washing vegetables, so I asked myself if there was a simple way to reuse it. That question became my whole project.",
             "<strong>Journalist:</strong> Was it difficult to get people to take you seriously?", "<strong>Amina:</strong> Honestly, yes. Some adults denied that a teenager could build something useful. But my teacher told me not to give up, and that advice changed everything.",
             "<strong>Journalist:</strong> What's next for you?", "<strong>Amina:</strong> I've claimed that this device could help thousands of families, and now I'm working with engineers to test it in real homes. I mentioned this project to a local news channel last week, and they want to broadcast a story about it soon.", head='An Interview with a Young Inventor')
sheet(P + '04-reading-interview', *MOD, 'Reading', 'An Interview with a Young Inventor', 4,
      'Read the interview. Notice the <strong>reporting verbs</strong> (<i>denied, told, claimed, mentioned</i>) inside the answers.', [
    mcq('Choose the correct answer', 'Circle A, B or C.', [
        ('What gave Amina the idea for her invention?', ['A school project', 'Watching her grandmother waste water', 'A book she read'], 1), ('How did some adults react to her project?', ['They supported her immediately', 'They doubted a teenager could do it', 'They ignored her completely'], 1),
        ('Who encouraged Amina not to give up?', ['Her grandmother', 'A journalist', 'Her teacher'], 2), ('What is Amina doing now?', ['Selling the device', 'Testing it in real homes', 'Studying engineering'], 1)], cols=1, stage='Understanding'),
    tf('True or False?', None, [
        ('Amina invented the device when she was 16.', True, None), ("Her grandmother helped her build the device.", False, 'she noticed her grandmother wasted water'), ('Every adult supported her.', False, 'some denied it was possible'),
        ('A news channel wants to broadcast a story.', True, None), ('The device is already in thousands of homes.', False, "it could help thousands — still testing")]),
    rewrite('Report what Amina said', 'Rewrite each quote in reported speech.', [
        ('"I noticed my grandmother wasted a lot of water."', 'Amina said that she had noticed her grandmother wasted a lot of water.'), ('"This device could help thousands of families."', 'Amina claimed that the device could help thousands of families.'),
        ('"I\'m working with engineers."', 'Amina said that she was working with engineers.')], arrow=' →<br>', stage='Using the language'),
    match('Words in context', 'Draw a line from each word to its meaning.', [
        ('device', 'a machine or tool'), ('seriously', 'in a way that shows respect'), ('encourage', 'give someone confidence'), ('project', 'a planned piece of work'), ('broadcast', 'send a programme on TV or radio')]),
    fill('Reporting verbs', 'Complete with <i>denied, told, claimed</i> or <i>mentioned</i>.', [
        'Some adults [denied] that a teenager could build something useful.', 'Her teacher [told] her not to give up.', 'Amina [claimed] that the device could help thousands of families.', 'She [mentioned] the project to a local news channel.'], long=True),
    rewrite('Write the questions', 'Write the journalist\'s questions in reported speech.', [
        ('"What gave you the idea?"', 'The journalist asked her what had given her the idea.'), ('"Was it difficult to get people to take you seriously?"', 'The journalist asked her if it had been difficult to get people to take her seriously.'),
        ('"What\'s next for you?"', 'The journalist asked her what was next for her.')], arrow=' →<br>'),
    cloze('Summary', 'Complete the summary with words from the box.', [
        'Amina [invented] a water-saving device when she was 16. Her [grandmother] gave her the idea. At first some [adults] did not take her seriously, but her teacher [encouraged] her. Now she is [testing] the device and a news [channel] wants to broadcast her story.'], bank='invented · grandmother · adults · encouraged · testing · channel'),
    write('Your interview', 'Write 3 questions and 3 answers for an interview with a person you admire. Then report one answer.', 6,
          "Q: What inspired you? A: My family. Q: What was the hardest moment? A: Losing my first job. Q: What is your advice? A: Never give up. She said that her family had inspired her.", 8),
], cando=['I can understand an interview.', 'I can spot reporting verbs.', 'I can report what someone said.'], pre=RT)

# ------------------------------------------------------------------ 4.5
TASK = '<div class="reading-text"><p><strong>Task.</strong> Your colleague Jamie called while you were out of the office and left this message:</p><p><em>"Tell them the meeting moved to 3 pm tomorrow, and ask them to bring the sales report. Also, could they call me back before 5 pm today?"</em></p><p>Write a short note to your boss reporting Jamie\'s message (60–70 words).</p></div>'
sheet(P + '05-writing-reporting-message', *MOD, 'Writing', 'A Message Reporting What Someone Said', 5,
      'Today you write a note that <strong>reports</strong> a message. Read the task carefully: Jamie\'s words become reported speech, and the time words change.', [
    match('Reporting structures', 'Draw a line from each verb to its structure.', [
        ('told', '+ object + that-clause / + object + to + infinitive (command)'), ('asked (a request)', '+ object + to + infinitive'), ('asked (a question)', '+ if / whether + clause'), ('said', '+ (that) clause')], stage='Warm-up'),
    rewrite('Report the message', 'Report each part of Jamie\'s message.', [
        ('"The meeting moved to 3 pm tomorrow."', 'He told you that the meeting had been moved to 3 pm the next day.'), ('"Please bring the sales report."', 'He asked you to bring the sales report.'), ('"Could you call me back before 5 pm today?"', 'He asked if you could call him back before 5 pm that day.')], arrow=' →<br>'),
    circle('Choose the correct form', None, [
        'He told me {that the meeting was|that was the meeting} at three.', 'She asked me {to call|call} her back.', 'He asked {if I could|could I} come.', 'They said the meeting {had moved*|has moved} to the next day.'.replace('{had moved*|has moved}','{had moved*|has moved}'), 'He told me {not to be*|don\'t be} late.'], stage='Practice'),
    fill('Complete the note', 'Complete with words from the box.', [
        'Hi, Jamie called while you were [out]. He [told] you the meeting had moved to 3 pm the [next] day, and he [asked] you to bring the sales report. He also asked [if] you could call him back before 5 pm today.'], bank='out · told · next · asked · if', long=True),
    order('Order the words', None, [
        ('called / while / Jamie / were / out / you', 'Jamie called while you were out.'), ('He / the / told / meeting / moved / had / you', 'He told you the meeting had moved.'), ('asked / He / bring / to / the / you / report', 'He asked you to bring the report.'),
        ('you / if / him / He / could / back / call / asked', 'He asked if you could call him back.'), ('Let / if / need / me / know / his / number / you', 'Let me know if you need his number.')], stage='Challenge'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('He said me that the meeting moved.', 'He told me that the meeting had moved.'), ('He asked me that I bring the report.', 'He asked me to bring the report.'), ('He said that the meeting is tomorrow.', 'He said that the meeting was the next day.'),
        ('She asked if could I call her.', 'She asked if I could call her.'), ('He told me to not forget.', 'He told me not to forget.'), ('Jamie called me while you was out.', 'Jamie called while you were out.')]),
    grid('Plan your note', 'Complete your plan (words, not sentences).', ['Part of the message', 'How I report it'], [
        ['Who called, when?', ''], ['Statement: meeting changed', ''], ['Request: bring the report', ''], ['Question: call back', ''], ['Closing', '']], 'Personal answers.', 5),
    write('Write your note', 'Write a note of 60–70 words reporting Jamie\'s message to your boss. Use reported speech throughout.', 8,
          "Hi, Jamie called while you were out. He told you the meeting had been moved to 3 pm the following day, and he asked you to bring the sales report. He also asked if you could call him back before 5 pm today. Let me know if you need his number. Thanks, Marta", 10),
], cando=['I can report a message.', 'I can report statements, requests and questions together.', 'I can write a note of 60–70 words.'],
      checklist=['I reported the statement (meeting time change) correctly.', 'I reported the request with <i>asked + to</i>.', 'I reported the question with <i>asked if</i>.', 'I changed tenses and time words (<i>tomorrow → the next day</i>).', 'I wrote 60–70 words and checked spelling.'], pre=TASK)

# ------------------------------------------------------------------ 4.6
sheet(P + '06-review-module-4', *MOD, 'General Review', "Module 4 Review — Other People’s Words", 6,
      'This is the review of Module 4. It uses only lessons 4.1–4.5: reported statements, questions, commands, <i>say / tell</i> and media vocabulary.', [
    cloze('Grammar cloze', 'Complete with the correct reported form.', [
        '"I\'m busy today," she said. → She said she [was] busy [that day]. "Did you call me yesterday?" he asked. → He asked me [if] I [had called] him the day before. "Close the window," the teacher said. → The teacher told the student [to close] the window. "Could you help me?" she said. → She asked us [to help] her. "I haven\'t finished," he said. → He said he [hadn\'t] finished.'], stage='Grammar'),
    circle('Circle the correct form', None, [
        'She {said|told*} me she was tired.', 'He asked me where {I lived*|did I live}.', 'The teacher told us {to open*|that we open} our books.', 'They said they {would*|will} come.', 'She asked me {to wait*|wait} outside.', 'He said it {has|had*} rained the day before.']),
    match('Vocabulary: media and reporting verbs', 'Draw a line from each word to its meaning.', [
        ('deny', 'To say something is not true.'), ('claim', 'To say something is true without proof.'), ('journalist', 'Someone who writes news stories.'), ('headline', 'The title of a news article.'), ('admit', 'To say you did something wrong.'), ('broadcast', 'To send a programme on TV or radio.')], stage='Vocabulary'),
    mcq('Mini-reading', 'Read the text. Circle A, B or C.', [
        ('What did the company deny?', ['Receiving complaints', 'That the product was faulty', 'Making the product'], 1), ('What did the spokesperson ask customers to do?', ['Return the product', 'Be patient', 'Stop complaining'], 1), ('When will the issue be fixed?', ['Within a week', 'Next month', 'Never'], 0)], cols=1, stage='Reading and writing',
        pre=reading("The company denied that the product was faulty, but they admitted receiving several complaints. A spokesperson claimed the issue would be fixed within a week and asked customers to be patient.", head='Company statement')),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('She said me she was tired.', 'She told me she was tired.'), ('He asked me where did I live.', 'He asked me where I lived.'), ('He told me that I close the window.', 'He told me to close the window.'), ('The news are bad.', 'The news is bad.'),
        ('He denied to take it.', 'He denied taking it.'), ('She told me to don\'t go.', 'She told me not to go.')]),
    order('Order the words', None, [
        ('me / told / She / to / wait', 'She told me to wait.'), ('asked / He / if / was / I / ready', 'He asked if I was ready.'), ('said / that / She / was / happy / she', 'She said that she was happy.'),
        ('us / not / The / told / to / teacher / talk', 'The teacher told us not to talk.'), ('journalist / The / the / asked / where / lived / mayor / he', 'The journalist asked the mayor where he lived.')]),
    write('A conversation', 'Write 3–4 sentences reporting a short conversation you had recently, using <i>say / tell</i> and reported statements or questions.', 5,
          "I spoke to my sister yesterday. She told me she had started a new job. I asked her if she liked it, and she said she was really enjoying it so far.", 8),
], cando=['I can report statements, questions and commands.', 'I can use reporting verbs and media vocabulary.', 'I can write a message reporting what someone said.'])
