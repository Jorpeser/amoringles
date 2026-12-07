import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../../scripts'))
from ws import *

I = "The exercises get harder step by step. Do them <strong>without</strong> looking at the lesson, then check the answer key and write your score in each box."
MOD = ('A2', 4, 'Rules &amp; Advice')
P = 'a2/m4/'
TRAPS = '<strong>Watch out!</strong> '

# ------------------------------------------------------------------ 4.1
sheet(P + '01-grammar-must-have-to', *MOD, 'Grammar', 'must / mustn\'t, have to / don\'t have to', 1, I, [
    fill('must or mustn\'t', 'Complete with <i>must</i> or <i>mustn\'t</i>.', [
        'You [mustn\'t] smoke in the hospital — it\'s forbidden.', 'You [must] wear a seatbelt in the car — it\'s the law.', 'You [mustn\'t] touch that — it\'s very hot!',
        'Passengers [must] turn off their phones during take-off.', 'Children [mustn\'t] play near the road.', 'You [must] show your ticket at the entrance.'], stage='Warm-up', cols=1,
         tip='<strong>must</strong> = obligation. <strong>mustn\'t</strong> = prohibition (don\'t do it!). <strong>have to</strong> = external obligation. <strong>don\'t have to</strong> = no obligation (it\'s optional).'),
    fill('have to or don\'t have to', 'Complete with the correct form of <i>have to</i>.', [
        'I [don\'t have to] wear a uniform at my job — it\'s optional.', 'She [doesn\'t have to] get up early on Saturdays — she can sleep in.', 'We [have to] show our passports at the border.',
        '[Do] you [have to] work this weekend?', 'He [has to] wear a tie at work.', '[Does] she [have to] pay?'], long=True),
    circle('mustn\'t or don\'t have to?', 'Choose the correct option — they mean very different things!', [
        'You {mustn\'t|don\'t have to*} pay — the tickets are free today.', 'You {mustn\'t*|don\'t have to} park here — it\'s a no-parking zone.', 'You {mustn\'t|don\'t have to*} bring your own equipment — the gym provides everything.',
        'You {mustn\'t*|don\'t have to} run near the pool — it\'s dangerous.', 'You {mustn\'t|don\'t have to*} wear a suit — jeans are fine.', 'Students {mustn\'t*|don\'t have to} copy in the exam.'], stage='Practice'),
    match('Signs and rules', 'Draw a line from each sign to the rule it gives.', [
        ('No smoking', "You mustn't smoke here."), ('Wear a helmet', 'You must wear a helmet.'), ('Free entry', "You don't have to pay."), ('Speed limit 30', "You mustn't drive faster than 30."),
        ('Tickets must be shown', 'You have to show your ticket.'), ('Optional: bring a snack', "You don't have to bring food.")]),
    rewrite('Change the sentence', 'Rewrite with the word in brackets so that the meaning is the same.', [
        ('It\'s necessary to wear a helmet. (have to)', 'You have to wear a helmet.'), ('It\'s forbidden to take photos. (mustn\'t)', "You mustn't take photos."), ('It isn\'t necessary to book. (don\'t have to)', "You don't have to book."),
        ('Is it necessary for her to pay? (have to)', 'Does she have to pay?'), ('It\'s necessary to be here at nine. (must)', 'You must be here at nine.')], arrow=' →<br>'),
    order('Order the words', None, [
        ('have / to / early / We / up / get', 'We have to get up early.'), ("mustn't / here / You / park", "You mustn't park here."), ('Do / to / pay / have / I / ?', 'Do I have to pay?'),
        ("doesn't / to / She / have / work / Sundays / on", "She doesn't have to work on Sundays."), ('must / your / You / show / passport', 'You must show your passport.')], stage='Challenge'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ("You don't must smoke here.", "You mustn't smoke here."), ('She must to go.', 'She must go.'), ('I have that work on Saturdays.', 'I have to work on Saturdays.'), ("He haves to wear a uniform.", 'He has to wear a uniform.'),
        ("You mustn't to run.", "You mustn't run."), ("Do I must pay?", "Do I have to pay? / Must I pay?")], tip=TRAPS + '<i>must</i> is a modal (no <i>to</i>, no <i>-s</i>, no <i>do</i>). <i>have to</i> is a normal verb: <i>has to, doesn\'t have to, Do you have to…?</i> <i>No tienes que</i> = <i>you don\'t have to</i> (not <i>mustn\'t</i>).'),
    write('School rules', 'Write 4 rules for your school, workplace or home. Use <i>must, mustn\'t, have to</i> and <i>don\'t have to</i>.', 4,
          "Students must arrive before nine. They mustn't use their phones in class. Everyone has to wear the uniform. We don't have to wear a tie.", 8),
], cando=['I can say what is obligatory and forbidden.', 'I can say what is not necessary.', 'I can tell <i>mustn\'t</i> from <i>don\'t have to</i>.'])

# ------------------------------------------------------------------ 4.2
sheet(P + '02-grammar-should', *MOD, 'Grammar', 'should / shouldn\'t &amp; Imperatives for Instructions', 2, I, [
    fill('Give advice', 'Complete with <i>should</i> or <i>shouldn\'t</i>.', [
        'You look tired. You [should] get more sleep.', 'You [shouldn\'t] eat so much sugar — it\'s not healthy.', 'If you\'re stressed, you [should] try yoga.', 'You [shouldn\'t] drive if you\'re feeling sleepy.',
        'You [should] drink more water.', 'He [shouldn\'t] work so late.'], stage='Warm-up', cols=1,
         tip='<strong>should + base verb</strong> = advice. <strong>Imperative</strong> = instruction: <i>Take two tablets. Don\'t drive.</i>'),
    match('Problem → advice', 'Draw a line from each problem to the best advice.', [
        ('I have a headache.', 'You should take a painkiller and rest.'), ("I can't sleep at night.", "You shouldn't drink coffee in the evening."), ('I feel very stressed.', 'You should try some relaxing exercises.'),
        ('I have a sore throat.', 'You should drink some warm tea with honey.'), ('I have a fever.', 'You should stay in bed.'), ('I have a toothache.', 'You should see a dentist.')]),
    circle('Choose the best advice', None, [
        '"I\'m always tired." — You {should*|shouldn\'t} go to bed earlier.', '"I have a cold." — You {should|shouldn\'t*} go out without a coat.', '"I want to be fit." — You {should*|shouldn\'t} do more exercise.',
        '"My eyes hurt." — You {should|shouldn\'t*} look at screens all day.', '"I have an exam tomorrow." — You {should|shouldn\'t*} stay up all night.', '"I\'m stressed." — You {shouldn\'t*|should} worry so much.'], stage='Practice'),
    rewrite('Make it an instruction', 'Rewrite each piece of advice as an instruction using the imperative.', [
        ('You should drink more water.', 'Drink more water.'), ("You shouldn't skip breakfast.", "Don't skip breakfast."), ('You should see a doctor.', 'See a doctor.'),
        ("You shouldn't touch it.", "Don't touch it."), ('You should take two tablets.', 'Take two tablets.')], arrow=' →<br>'),
    order('Order the words', None, [
        ('should / You / more / sleep', 'You should sleep more.'), ("shouldn't / eat / You / too / sweets / many", "You shouldn't eat too many sweets."), ('What / I / should / do / ?', 'What should I do?'),
        ('see / Should / I / doctor / a / ?', 'Should I see a doctor?'), ('drink / lots / Don\'t / coffee / of', "Don't drink lots of coffee.")], stage='Challenge'),
    dialog('At the chemist\'s', 'Complete the dialogue with <i>should, shouldn\'t, take, don\'t, rest</i> and <i>sore</i>.', [
        ('Customer', 'I have a [sore] throat and a headache. What [should] I do?'), ('Chemist', 'You [should] [rest] and drink warm tea. [Take] these tablets twice a day.'),
        ('Customer', 'Is there anything I shouldn\'t do?'), ('Chemist', 'Yes, you [shouldn\'t] drink cold drinks. And [don\'t] go out without a scarf.')]),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('You should to go to bed.', 'You should go to bed.'), ('You should sleeps more.', 'You should sleep more.'), ("You don't should drink coffee.", "You shouldn't drink coffee."), ('You should to go to the doctor.', 'You should go to the doctor.'),
        ('I think you should not to worry.', "I think you shouldn't worry."), ('Do I should call him?', 'Should I call him?')], tip=TRAPS + '<i>should</i> is a modal: no <i>to</i>, no <i>-s</i>, no <i>do</i>. Spanish <i>deberías</i> = <i>you should</i>.'),
    write('Give advice', 'A friend says: <i>"I\'m always tired at work."</i> Write 4 pieces of advice. Use <i>should, shouldn\'t</i> and an imperative.', 4,
          "You should go to bed earlier. You shouldn't drink coffee after six. Take a short walk at lunchtime. Don't use your phone in bed.", 8),
], cando=['I can give advice with <i>should / shouldn\'t</i>.', 'I can give instructions with the imperative.', 'I can ask for advice.'])

# ------------------------------------------------------------------ 4.3
sheet(P + '03-vocabulary-health-signs', *MOD, 'Vocabulary', 'Health, Body &amp; Signs', 3, I, [
    match('Symptom and body part', 'Draw a line from each problem to the body part.', [
        ('headache', 'head'), ('stomachache', 'stomach'), ('sore throat', 'throat'), ('backache', 'back'), ('toothache', 'teeth'), ('earache', 'ear')], stage='Warm-up'),
    sort('Who helps you?', 'Write each word in the correct column.', None, {'Places and people': ['doctor', 'dentist', 'chemist\'s', 'hospital'], 'Things for being ill': ['painkiller', 'prescription', 'thermometer', 'tablet']}),
    wordsearch('Health word search', 'Find the health words in the grid.', ['fever', 'cough', 'cold', 'doctor', 'rash', 'dentist', 'tablet', 'throat'], size=12, stage='Practice'),
    cross('Health crossword', 'Complete the crossword.', [('DOCTOR', 0, 0, 'A'), ('DENTIST', 0, 0, 'D'), ('COLD', 0, 2, 'D'), ('RASH', 0, 5, 'D')],
          {'DOCTOR': 'You see this person when you are ill.', 'DENTIST': 'You see this person when your teeth hurt.', 'COLD': 'You have a runny nose and sneeze: you have a ___.', 'RASH': 'Red spots on your skin.'}),
    match('Signs and notices', 'Draw a line from each sign to its meaning.', [
        ('Staff only', 'Only employees can go in here.'), ('No entry', 'You cannot go through this door.'), ('Wet floor', 'Be careful, you might slip.'), ('Out of order', "This machine doesn't work."),
        ('Keep off the grass', "Don't walk on the grass."), ('Fragile', 'Handle with care.')]),
    fill('Complete the sentence', 'Complete with a word from the box.', [
        'If you have a fever, you should take your [temperature].', 'You should see a [doctor] if you\'re seriously ill.', 'You can buy [painkillers] at the chemist\'s for mild pain.',
        'The doctor gave me a [prescription] for the medicine.', 'I have a [cough] and a sore throat.', 'My ankle is [swollen] — I think I\'ve broken it.'], long=True, stage='Challenge',
         bank='temperature · doctor · painkillers · prescription · cough · swollen'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('I have pain in my head.', 'I have a headache.'), ('I am constipated (= I have a cold).', 'I have a cold.'), ('I have 38 of fever.', 'I have a temperature of 38.'),
        ('I have a dolor of stomach.', 'I have a stomachache.'), ('My throat hurts me.', 'My throat hurts.'), ('The medicine is in the pharmacy.', "The medicine is at the chemist's.")],
            tip=TRAPS + '<i>constipado</i> ≠ <i>constipated</i>. For pain use <i>I have a …ache</i> or <i>My … hurts</i> (no <i>me</i>).'),
    write('What should they do?', 'Read each situation and write advice using <i>should</i>. Two sentences each.', 6,
          "Marco has a bad cold and a fever: he should stay in bed and drink lots of water. Ana hurt her ankle playing football: she should rest and put ice on it. She should also see a doctor.", 8),
], cando=['I can name common illnesses and body parts.', 'I can understand signs and notices.', 'I can say what someone should do when ill.'])

# ------------------------------------------------------------------ 4.4
RT = reading("PLEASE USE THE OTHER DOOR — THIS ONE IS OUT OF ORDER", head='Sign 1') + reading("MEDICINE MUST BE TAKEN WITH FOOD, NOT ON AN EMPTY STOMACH", head='Sign 2') + reading(
    "Hi, the dentist called — you don't need to come in tomorrow, but please call back to arrange a new appointment.", head='Text message') + reading("VISITORS MUST SIGN IN AT RECEPTION BEFORE ENTERING THE BUILDING", head='Sign 4')
sheet(P + '04-reading-signs-notices', *MOD, 'Reading', 'Signs, Notices &amp; Short Messages', 4,
      'Read each sign or message, then do the exercises. Signs use short, compressed language: <strong>expand it in your head</strong> (<i>"No entry" = You can\'t enter.</i>).', [
    mcq('What does it mean?', 'Choose the correct meaning, A, B or C.', [
        ('Sign 1', ['This door is locked at night.', "This door doesn't work — use a different one.", 'This door is for staff only.'], 1), ('Sign 2', ['Take this medicine before eating.', 'Take this medicine together with a meal.', "Don't take this medicine with food."], 1),
        ('Text message', ['The appointment tomorrow is cancelled; call to reschedule.', 'The appointment tomorrow is confirmed.', "The dentist doesn't want any more appointments."], 0),
        ('Sign 4', ['Visitors can enter freely.', 'Visitors need to register at reception first.', 'Visitors are not allowed in the building.'], 1)], cols=1, stage='Understanding'),
    tf('True or False?', None, [
        ('You can use the door in Sign 1.', False, 'it is out of order'), ('You should take the medicine after you finish a meal.', False, 'with food'), ('The dentist wants you to call back.', True, None),
        ('Visitors must go to reception first.', True, None), ('The appointment is today.', False, 'tomorrow'), ('You can take the medicine on an empty stomach.', False, 'not on an empty stomach')]),
    match('Where would you see it?', 'Draw a line from each sign to the place where you would see it.', [
        ('Wet floor', 'a shop or a corridor'), ('Take 2 tablets daily', 'a medicine box'), ('Staff only', 'a restaurant kitchen door'), ('Please queue here', 'a bank or a ticket office'),
        ('Mind the gap', 'a train station')], stage='Using the language'),
    rewrite('Make it longer', 'Write each sign as a full sentence.', [
        ('NO ENTRY', "You can't go in."), ('NO PARKING', "You mustn't park here."), ('SILENCE PLEASE', 'You should be quiet.'), ('WASH HANDS', 'You must wash your hands.'), ('EXIT ONLY', 'You can only go out here.')], arrow=' →<br>'),
    circle('must or don\'t have to?', 'Read the notice and choose.', [
        '"Visitors must sign in." → You {have to sign in*|don\'t have to sign in}.', '"Booking is not necessary." → You {have to book|don\'t have to book*}.', '"Do not touch." → You {mustn\'t touch*|don\'t have to touch}.',
        '"Staff only." → Visitors {mustn\'t enter*|don\'t have to enter}.'], cols=1),
    fill('Complete the reply', 'Reply to the dentist\'s message. Complete with words from the box.', [
        'Hello, thank you for your [message]. I\'m [sorry] I can\'t come [tomorrow]. Can I [make] a new [appointment] for Friday?'], long=True, bank='message · sorry · tomorrow · make · appointment'),
    order('Order the words', None, [
        ('call / Please / back / me', 'Please call me back.'), ('need / come / You / to / don\'t / in', "You don't need to come in."), ('a / arrange / new / appointment / to', 'to arrange a new appointment'),
        ('must / in / visitors / sign', 'Visitors must sign in.'), ('use / Please / other / the / door', 'Please use the other door.')]),
    write('Write a sign', 'Write 3 signs for a school, a gym or a hospital. Then write the full sentence for each.', 3,
          "NO PHONES → You mustn't use your phone in class. SILENCE → You should be quiet. WASH YOUR HANDS → You must wash your hands.", 8),
], cando=['I can understand signs and short notices.', 'I can understand short messages with instructions.', 'I can write simple signs and notices.'], pre=RT)

# ------------------------------------------------------------------ 4.5
MODEL = '<div class="reading-text"><p>Hi Marco,<br>You have a cold, so you <u>should</u> stay warm and drink lots of water. You <u>mustn\'t</u> go to work today — just rest! <u>Don\'t forget</u> to take your temperature later.<br>See you soon, Ana</p></div>'
sheet(P + '05-writing-advice-note', *MOD, 'Writing', 'A Note with Instructions or Advice', 5,
      'Today you write a short note with advice and instructions. Notice how the model uses three different "voices". Then plan and write.', [
    match('Read the model note', 'Draw a line from each sentence of the note to its function.', [
        ('You should stay warm and drink lots of water.', 'advice'), ("You mustn't go to work today.", 'a rule'), ("Don't forget to take your temperature.", 'an instruction'), ('Just rest!', 'an instruction')], stage='Warm-up'),
    fill('Complete the phrases', 'Complete each phrase with one word.', [
        'You [should] see a doctor.', 'You [mustn\'t] go to work.', '[Don\'t] forget your keys.', 'Remember [to] call me.', 'I think you [should] rest.', '[Take] two tablets every day.'], cols=1),
    circle('Choose the best phrase', None, [
        '{You should*|You should to} rest.', '{Don\'t forget*|Not forget} to call.', "You {mustn't*|don't must} smoke here.", 'I think you {should*|must to} talk to him.', '{Take care!*|Take caring!}', 'Remember {to call*|call} me.'], stage='Practice'),
    order('Order the words', None, [
        ('should / You / warm / stay', 'You should stay warm.'), ("forget / Don't / your / medicine", "Don't forget your medicine."), ('mustn\'t / work / today / go / to / You', "You mustn't go to work today."),
        ('to / Remember / call / me', 'Remember to call me.'), ('should / I / think / you / rest', 'I think you should rest.')]),
    cloze('Finish the note', 'Complete the note with words from the box.', [
        'Hi Lucy, Welcome to the team! You [should] arrive at 8:30 on your first day. You [mustn\'t] be late, because we have a meeting. You [don\'t have to] bring lunch — we provide it. [Don\'t] forget your ID card! See you [soon], Tom'],
          bank='should · mustn\'t · don\'t have to · Don\'t · soon', stage='Challenge'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('You should to rest.', 'You should rest.'), ('Not forget your keys.', "Don't forget your keys."), ("You don't must be late.", "You mustn't be late."), ('You have to go the doctor.', 'You have to go to the doctor.'),
        ('Kisses, Ana', 'Love, Ana / See you soon, Ana'), ('I wait you at six.', "I'll wait for you at six.")]),
    grid('Plan your note', 'Complete your plan (words or short phrases).', ['Point', 'Your ideas'], [
        ['Who is the note for, and why?', ''], ['One piece of advice (should / shouldn\'t)', ''], ['One rule (must / mustn\'t / have to)', ''], ['One instruction (imperative)', ''], ['Greeting and closing', '']], 'Personal answers.', 5),
    write('Write your note', 'Write a note (30–40 words) to someone who is ill or starting a new job. Use <i>should / shouldn\'t</i>, <i>must / mustn\'t</i> and an imperative.', 7,
          "Hi Lucy, Welcome to the team! You should arrive at 8:30 on your first day. You mustn't be late, because we have a meeting. You don't have to bring lunch. Don't forget your ID card! See you soon, Tom", 10),
], cando=['I can give advice, rules and instructions in a note.', 'I can use a greeting and closing.', 'I can write a short note of 30–40 words.'],
      checklist=['I used <i>should / shouldn\'t</i> for advice.', 'I used <i>must / mustn\'t</i> or <i>have to</i> for a rule.', 'I used an imperative (e.g. <i>Don\'t forget…</i>).', 'I wrote a greeting and a closing.', 'I wrote 30–40 words and checked spelling.'], pre=MODEL)

# ------------------------------------------------------------------ 4.6
sheet(P + '06-review-module-4', *MOD, 'General Review', 'Module 4 Review — Rules &amp; Advice', 6,
      'This is the review of Module 4. It uses only lessons 4.1–4.5: <i>must, have to, should</i>, imperatives, health vocabulary and signs.', [
    cloze('Grammar cloze', 'Complete with <i>must / mustn\'t, have to / don\'t have to</i> or <i>should / shouldn\'t</i>.', [
        'At this gym, you [must] bring your own towel — it\'s a rule. You [don\'t have to] pay extra for classes, they\'re included. If you\'re new, you [should] ask a trainer for help with the machines. You [mustn\'t] leave your bag on the floor — it\'s dangerous. You [shouldn\'t] train too hard on the first day.'], stage='Grammar'),
    circle('Circle the correct form', None, [
        'You {mustn\'t*|don\'t have to} smoke here.', 'She {has to*|have to} wear a uniform.', 'You {should to|should*} see a doctor.', 'You {don\'t have to*|mustn\'t} pay — it\'s free.', '{Do you have to*|Must you to} work on Sundays?', 'You {shouldn\'t*|don\'t should} eat so much sugar.']),
    match('Vocabulary: health and signs', 'Draw a line from each word or sign to its meaning.', [
        ('painkiller', 'Medicine for pain.'), ('sore throat', 'Pain in your throat.'), ('Out of order', "This machine doesn't work."), ('Staff only', 'Only employees allowed.'), ('Wet floor', 'You might slip.'), ('prescription', 'A paper from the doctor for medicine.')], stage='Vocabulary'),
    mcq('Mini-reading', 'Read the notice. Circle A, B or C.', [
        ('What must visitors wear?', ['Gloves', 'A mask', 'A uniform'], 1), ('Do visitors need to book in advance?', ['Yes, always', 'No', 'Only at weekends'], 1), ('Who should contact reception first?', ['Everybody', 'Groups of more than 5', 'Nobody'], 1)], cols=1, stage='Reading and writing',
        pre=reading("All visitors must wear a mask in this area and must not touch the equipment. You don't have to book in advance, but groups of more than 5 people should contact reception first.", head='Notice')),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ("You don't must smoke here.", "You mustn't smoke here."), ('She must to go.', 'She must go.'), ('You should to rest.', 'You should rest.'), ('I have pain in my head.', 'I have a headache.'),
        ("Not forget your keys.", "Don't forget your keys."), ('Do I should call him?', 'Should I call him?')]),
    order('Order the words', None, [
        ('have / to / We / early / get / up', 'We have to get up early.'), ('should / You / more / sleep', 'You should sleep more.'), ("don't / pay / to / You / have", "You don't have to pay."),
        ('mustn\'t / here / You / park', "You mustn't park here."), ('What / should / I / do / ?', 'What should I do?')]),
    write('Advice for a visitor', 'Write 3–4 sentences of advice for someone visiting your country for the first time. Use <i>should, must</i> and <i>don\'t have to</i>.', 5,
          "You should try the local food. You must carry your ID with you. You mustn't leave your bag alone. You don't have to speak Spanish, but it helps. Don't forget your sunscreen!", 8),
], cando=['I can use <i>must, have to</i> and <i>should</i>.', 'I can understand health vocabulary and signs.', 'I can write short advice and notes.'])
