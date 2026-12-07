import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../../scripts'))
from ws import *

I = "The exercises get harder step by step. Do them <strong>without</strong> looking at the lesson, then check the answer key and write your score in each box."
MOD = ('B1', 5, 'Passive &amp; Processes')
P = 'b1/m5/'
TRAPS = '<strong>Watch out!</strong> '

# ------------------------------------------------------------------ 5.1
sheet(P + '01-grammar-passive-present-past', *MOD, 'Grammar', 'Passive Voice — Present &amp; Past', 1, I, [
    rewrite('Transform into the passive', 'Rewrite each sentence in the passive. Keep the same tense.', [
        ('Millions of people speak English.', 'English is spoken by millions of people.'), ('They built this bridge in 1932.', 'This bridge was built in 1932.'), ('The company employs 500 people.', '500 people are employed by the company.'),
        ('Someone stole my bike last night.', 'My bike was stolen last night.'), ('They sell these shoes in Spain.', 'These shoes are sold in Spain.')], arrow=' →<br>', stage='Warm-up',
            tip='<strong>Passive</strong> = <i>be + past participle</i>: <i>is made, are sold, was built, were invented</i>. Use <i>by</i> only if the doer is important. The object of the active sentence becomes the subject.'),
    fill('Complete with the passive', 'Use the passive form of the verb in brackets (present or past).', [
        'This wine [is made] (make) from grapes grown locally.', 'The Mona Lisa [was painted] (paint) by Leonardo da Vinci.', 'Recycled paper [is used] (use) to make these boxes.', 'The email [was sent] (send) yesterday afternoon.',
        'These cars [are produced] (produce) in Germany.', 'The thieves [were caught] (catch) last night.'], long=True),
    circle('Active or passive?', 'Choose the correct form.', [
        'English {speaks|is spoken*} all over the world.', 'The bridge {built|was built*} in 1932.', 'Somebody {cleans*|is cleaned} this office every evening.', 'The flight {cancelled|was cancelled*} because of the storm.', 'The chef {cooked*|was cooked} an amazing meal.', 'Thousands of photos {are taken*|take} every day.'], stage='Practice'),
    rewrite('Choose the focus', 'Decide if the focus is on the doer (active) or the action/result (passive), then rewrite if needed.', [
        ('Somebody cleans this office every evening. (focus on the office)', 'This office is cleaned every evening.'), ('The chef cooked an amazing meal. (focus on the chef)', 'No change — keep active: The chef cooked an amazing meal.'),
        ('They cancelled the flight because of the storm. (focus on the flight)', 'The flight was cancelled because of the storm.'), ('Picasso painted Guernica. (focus on Picasso)', 'No change — keep active: Picasso painted Guernica.')], arrow=' →<br>'),
    match('Questions and answers', 'Draw a line from each passive question to its answer.', [
        ('Where is coffee grown?', 'In Brazil and Colombia.'), ('Who was Hamlet written by?', 'By Shakespeare.'), ('When was the telephone invented?', 'In 1876.'), ('How is cheese made?', 'From milk.'), ('Where were the 1992 Olympics held?', 'In Barcelona.')]),
    dialog('A factory visit', 'Complete the dialogue with the passive.', [
        ('Guide', 'These chairs [are made] (make) from recycled plastic.'), ('Visitor', 'Where [are] they [sold] (sell)?'), ('Guide', 'They [are exported] (export) to twenty countries. This model [was designed] (design) last year.'),
        ('Visitor', 'And who [was] it [designed] (design) by?'), ('Guide', 'It [was designed] (design) by a young Spanish designer.')], stage='Challenge'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('English speaks in many countries.', 'English is spoken in many countries.'), ('The window was break yesterday.', 'The window was broken yesterday.'), ('The cars are make in Spain.', 'The cars are made in Spain.'), ('It was invented from Edison.', 'It was invented by Edison.'),
        ('Here is spoken English.', 'English is spoken here.'), ('The book was wrote by Cervantes.', 'The book was written by Cervantes.')], tip=TRAPS + 'Spanish passive reflexive (<i>se habla inglés</i>) = <strong>English is spoken</strong>. Use <i>by</i> (not <i>from</i>) for the doer. Use the <strong>participle</strong> (<i>made, written, broken</i>).'),
    write('Describe a product', 'Write 3 passive sentences about how a product you use is made or produced.', 3,
          "Olive oil is made from olives. The olives are picked in autumn and are taken to a factory. The oil is sold in bottles all over the world.", 8),
], cando=['I can form the passive in the present and past.', 'I can choose active or passive.', 'I can say what happens to things and by whom.'])

# ------------------------------------------------------------------ 5.2
sheet(P + '02-grammar-have-get-something-done', *MOD, 'Grammar', 'have / get something done', 2, I, [
    circle('Myself or someone else?', 'Choose A (I do it myself) or B (someone does it for me).', [
        'I cut my own hair. → {I do it myself*|Someone does it for me}', 'I have my hair cut every month. → {I do it myself|Someone does it for me*}', 'She fixed her car herself. → {She did it herself*|Someone did it for her}',
        'She got her car fixed at the garage. → {She did it herself|Someone did it for her*}', 'We had the house painted. → {We painted it|Someone painted it for us*}'], cols=1, stage='Warm-up',
           tip='<strong>have / get + object + past participle</strong> = someone else does something for you: <i>I had my hair cut. / I\'m getting my car repaired.</i> (<i>get</i> is more informal).'),
    fill('Complete with have / get', 'Use <i>have / get + object + past participle</i>.', [
        'I need to [get] my phone [repaired] (repair) — the screen is broken.', 'We [had] the house [painted] (paint) last month.', 'She\'s going to [have] her photos [printed] (print) at the shop.', 'Did you [have] your teeth [checked] (check) recently?',
        'He [gets] his car [washed] (wash) every week.', 'I\'m [having] my hair [cut] (cut) tomorrow.'], long=True),
    rewrite('Rewrite using the causative', 'Rewrite each sentence using <i>have / get something done</i>.', [
        ('Someone is cleaning my carpets today.', "I'm having my carpets cleaned today."), ('A hairdresser cut her hair yesterday.', 'She had her hair cut yesterday.'), ('A mechanic is going to repair our car.', 'We are going to have our car repaired.'),
        ('A photographer took our wedding photos.', 'We had our wedding photos taken.'), ('A plumber fixed the tap.', 'I got the tap fixed.')], arrow=' →<br>', stage='Practice'),
    match('Who do you call?', 'Draw a line from each service to the situation.', [
        ('have your hair cut', 'at the hairdresser\'s'), ('have your car serviced', 'at the garage'), ('have your teeth checked', 'at the dentist\'s'), ('have a suit made', 'at the tailor\'s'), ('have your eyes tested', 'at the optician\'s')]),
    circle('Correct form', None, [
        'I {have repaired my phone|have my phone repaired*}.', 'She {got her hair cut*|got cut her hair} yesterday.', "We're going to {have the kitchen painted*|have painted the kitchen}.", 'Did you {get your car washed*|get washed your car}?', 'He {has had|has*} his windows cleaned every month.'], stage='Challenge'),
    order('Order the words', None, [
        ('my / I / car / get / need / to / serviced', 'I need to get my car serviced.'), ('had / She / her / cut / hair', 'She had her hair cut.'), ('having / We / are / painted / the / house', 'We are having the house painted.'),
        ('your / Where / do / you / teeth / checked / have / ?', 'Where do you have your teeth checked?'), ('photo / taken / He / his / got', 'He got his photo taken.')]),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('I cut my hair at the hairdresser.', 'I have my hair cut at the hairdresser.'), ('I have repaired the car yesterday.', 'I had the car repaired yesterday.'), ('She made her hair cut.', 'She had her hair cut.'),
        ('We have the house painted yesterday.', 'We had the house painted yesterday.'), ('I am going to cut me the hair.', 'I am going to get my hair cut.'), ('He has done his photo.', 'He has had his photo taken.')],
            tip=TRAPS + 'Spanish <i>me corté el pelo</i> can mean someone else cut it. In English: <i>I had my hair cut</i> (not <i>I cut my hair</i> unless you did it yourself).'),
    write('Services you use', 'Write 4 sentences about services you have done for you regularly (haircut, car service…). Use <i>have / get</i>.', 4,
          "I have my hair cut every two months. My parents get the car serviced once a year. Last week I had my eyes tested. I'm going to get my phone repaired tomorrow.", 8),
], cando=['I can use <i>have / get something done</i>.', 'I can name common services.', 'I can talk about things others do for me.'])

# ------------------------------------------------------------------ 5.3
sheet(P + '03-vocabulary-processes-inventions', *MOD, 'Vocabulary', 'Processes, Inventions &amp; News', 3, I, [
    match('Invention and inventor', 'Draw a line from each invention to its inventor.', [
        ('the telephone', 'Alexander Graham Bell'), ('the light bulb', 'Thomas Edison'), ('the World Wide Web', 'Tim Berners-Lee'), ('penicillin', 'Alexander Fleming'), ('the printing press', 'Johannes Gutenberg')], stage='Warm-up'),
    fill('Process vocabulary', 'Complete with a word from the box.', [
        'The cotton is grown and harvested as the [raw materials].', 'The fabric is then [manufactured] into T-shirts in a factory.', 'Once ready, the T-shirts are [packaged] in boxes.', 'Finally, the boxes are [delivered] to shops around the country.', 'The machine is [switched on] with one button.', 'The factory [exports] goods to 30 countries.'], long=True,
         bank='raw materials · manufactured · packaged · delivered · switched on · exports'),
    rewrite('Sequencers', 'Number these sequencers in a logical order for describing a process (1–4).', [
        ('Finally', '4'), ('First', '1'), ('After that', '3'), ('Next', '2')], arrow=' → ', stage='Practice'),
    wordsearch('Process word search', 'Find the words in the grid.', ['invention', 'factory', 'machine', 'harvest', 'package', 'deliver', 'produce', 'process'], size=13),
    cross('Factory crossword', 'Complete the crossword.', [('MANUFACTURE', 0, 0, 'A'), ('MATERIAL', 0, 0, 'D'), ('FACTORY', 0, 4, 'D'), ('COTTON', 0, 6, 'D'), ('EXPORT', 0, 10, 'D')],
          {'MANUFACTURE': 'To make goods in a factory.', 'MATERIAL': 'What something is made from.', 'FACTORY': 'A building where products are made.', 'COTTON': 'A soft plant used to make T-shirts.', 'EXPORT': 'To send goods to another country.'}, stage='Challenge'),
    circle('Odd one out', None, [
        '{harvest|manufacture|produce|inventor*}', '{light bulb|telephone|penicillin|factory*}', '{first|next|finally|because*}', '{box|packaging|container|inventor*}', '{export|deliver|ship|invent*}'], sep=' — '),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('The telephone was invented from Bell.', 'The telephone was invented by Bell.'), ('The machine is made in Germany from my uncle.', 'The machine is made in Germany by my uncle.'), ('First of all, the beans are drying.', 'First, the beans are dried.'),
        ('The invention of the radio is attributed to Marconi.', 'Radio was invented by Marconi.'), ('The process is explained in the step by step.', 'The process is explained step by step.'), ('Then they are send to the shops.', 'Then they are sent to the shops.')]),
    write('A modern invention', 'What invention do you think has changed the world the most? Why? Write 4 sentences using the passive.', 4,
          "I think the internet has changed the world the most. It was invented in the 1980s. Today, information is shared in seconds, and billions of messages are sent every day. It has also changed how products are sold.", 8),
], cando=['I can name famous inventions and inventors.', 'I can describe a process with sequencers.', 'I can use process vocabulary.'])

# ------------------------------------------------------------------ 5.4
RT = reading("Chocolate begins its life as cacao beans, which are grown on trees in hot, humid regions near the equator. First, the pods are harvested by hand and cut open, and the beans inside are removed. The beans are then left to ferment for several days, which develops their flavour. After fermentation, the beans are dried in the sun and shipped to factories around the world.",
             "There, they are roasted, a process that gives chocolate its familiar smell. Next, the shells are removed and the beans are ground into a thick paste called chocolate liquor. Sugar, milk, and other ingredients are added at this stage, depending on the type of chocolate being made.",
             "The mixture is then refined until it becomes completely smooth, before being tempered — a careful heating and cooling process that gives chocolate its shine and snap. Finally, the chocolate is poured into moulds, cooled, and packaged, ready to be delivered to shops all over the world.", head='How Chocolate Is Made')
sheet(P + '04-reading-how-chocolate-is-made', *MOD, 'Reading', 'How Chocolate Is Made', 4,
      'Read the text about a production process. Notice how the <strong>passive</strong> and <strong>sequencers</strong> (<i>first, then, next, finally</i>) describe each step.', [
    mcq('Choose the correct answer', 'Circle A, B or C.', [
        ('Where are cacao beans grown?', ['In cold regions', 'Near the equator', 'Underground'], 1), ('Why are the beans fermented?', ['To make them bigger', 'To develop their flavour', 'To remove the shells'], 1),
        ('What does tempering give the chocolate?', ['Its colour', 'Its shine and snap', 'Its shape'], 1), ('Where are the beans dried?', ['In the sun', 'In the factory', 'In the oven'], 0)], cols=1, stage='Understanding'),
    rewrite('Order the process', 'Number these steps in the order they happen, 1 to 6. Write the number after the arrow.', [
        ('The beans are roasted.', '3'), ('The pods are harvested and opened.', '1'), ('The chocolate is tempered.', '5'), ('The beans are fermented and dried.', '2'), ('The chocolate is poured into moulds and packaged.', '6'), ('The beans are ground into chocolate liquor.', '4')], arrow=' → '),
    tf('True or False?', None, [
        ('The pods are harvested by machine.', False, 'by hand'), ('Sugar and milk are added after grinding.', True, None), ('The mixture is refined until it is smooth.', True, None), ('Chocolate is packaged before it is poured into moulds.', False, 'poured first'),
        ('The beans are roasted in the factory.', True, None)]),
    rewrite('Find the passive', 'Find and copy 2 examples of the passive from the text.', [
        ('Example 1:', 'e.g. the pods are harvested by hand'), ('Example 2:', 'e.g. the beans are ground into a thick paste / the chocolate is poured into moulds')], arrow=' ', stage='Using the language'),
    match('Words in context', 'Draw a line from each word to its meaning.', [
        ('humid', 'hot and wet air'), ('ferment', 'change slowly by natural chemical action'), ('roast', 'cook with dry heat'), ('refine', 'make smoother or purer'), ('temper', 'heat and cool carefully')]),
    fill('Passive in context', 'Complete with the passive form.', [
        'The pods [are harvested] (harvest) by hand.', 'The beans [are dried] (dry) in the sun.', 'The shells [are removed] (remove) after roasting.', 'The chocolate [is packaged] (package) and delivered to shops.'], long=True),
    cloze('Summary', 'Complete the summary with words from the box.', [
        'Chocolate is made from [cacao] beans. The beans are [harvested], fermented and [dried]. Then they are roasted and [ground] into a paste. Sugar and milk are [added], the mixture is refined and [tempered], and finally the chocolate is [poured] into moulds.'],
          bank='cacao · harvested · dried · ground · added · tempered · poured'),
    write('Your process', 'Write 4–5 sentences describing how a food you like is made. Use the passive and sequencers.', 5,
          "First, the milk is collected from the cows. Then it is heated and bacteria are added. After that, the mixture is left for several hours. Next, it is cut and pressed. Finally, the cheese is stored for months before it is sold.", 8),
], cando=['I can understand a process text.', 'I can spot the passive and sequencers.', 'I can describe a process.'], pre=RT)

# ------------------------------------------------------------------ 5.5
MODEL = '<div class="reading-text"><p><strong>How bread is made</strong><br>Bread is made through a simple but careful process. <u>First</u>, flour, water, yeast and salt are mixed together to form dough. <u>Then</u>, the dough is kneaded until it becomes smooth and elastic. <u>After that</u>, it is left to rise for about an hour in a warm place. <u>Next</u>, it is shaped and placed in the oven. <u>Finally</u>, the bread is baked for 30 minutes and left to cool.</p></div>'
sheet(P + '05-writing-describing-a-process', *MOD, 'Writing', 'Describing a Process', 5,
      'Today you describe a process step by step, in about 100 words. Study the model: <strong>sequencers + passive voice</strong>.', [
    fill('Passive sequencers', 'Complete each step with the passive voice.', [
        'First, the coffee beans [are picked] (pick) by hand.', 'Then, they [are dried] (dry) in the sun.', 'After that, the beans [are roasted] (roast) at a high temperature.', 'Finally, the coffee [is packaged] (package) and [sent] (send) to shops.'], long=True, stage='Warm-up'),
    match('Sequencers', 'Draw a line from each sequencer to its use.', [
        ('First,', 'the first step'), ('Then / Next,', 'the following steps'), ('After that,', 'a step after another'), ('Finally,', 'the last step'), ('Meanwhile,', 'at the same time')]),
    circle('Active or passive?', None, [
        'The tea leaves {pick|are picked*} by hand.', 'First, the milk {is heated*|heats}.', 'Then they {add|are added*} sugar.'.replace('they {add|are added*} sugar','sugar {adds|is added*}'), 'The bread {is baked*|bakes} for 30 minutes.', 'The boxes {are loaded*|load} onto a lorry.'], stage='Practice'),
    rewrite('Join the steps', 'Join each pair of steps with a sequencer and the passive.', [
        ('Mix the flour and water. Knead the dough.', 'First, the flour and water are mixed. Then the dough is kneaded.'), ('Pick the fruit. Wash the fruit.', 'First, the fruit is picked. After that, it is washed.'),
        ('Heat the milk. Add the sugar.', 'First, the milk is heated. Next, the sugar is added.')], arrow=' →<br>'),
    cloze('Complete the model', 'Complete the paragraph with words from the box.', [
        'Bread is [made] through a simple but careful process. [First], flour, water, yeast and salt are mixed together. [Then], the dough is kneaded. [After] that, it is left to rise. Next, it is shaped and placed in the [oven]. [Finally], the bread is baked and left to cool.'], bank='made · First · Then · After · oven · Finally', stage='Challenge'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('First of all, the dough mixes.', 'First, the dough is mixed.'), ('After, the bread is bake.', 'After that, the bread is baked.'), ('The coffee is send to shops.', 'The coffee is sent to shops.'), ('Finally, it is putted in the oven.', 'Finally, it is put in the oven.'),
        ('At the end of all, it is packed.', 'Finally, it is packed.'), ('It is dried by the sun.', 'It is dried in the sun.')], tip=TRAPS + 'Sequencers: <i>First, Then, Next, After that, Finally</i> (not <i>At the end of all</i>). Irregular participles: <i>sent, put, made, ground</i>.'),
    grid('Plan your process', 'Complete your plan (words or short phrases).', ['Step', 'What happens?'], [
        ['Step 1 (First)', ''], ['Step 2 (Then)', ''], ['Step 3 (After that)', ''], ['Step 4 (Next)', ''], ['Step 5 (Finally)', '']], 'Personal answers.', 5),
    write('Write your description', 'Write 100 words describing a process, step by step. Use the passive voice and sequencers (<i>first, then, after that, finally</i>).', 10,
          "Bread is made through a simple but careful process. First, flour, water, yeast and salt are mixed together to form dough. Then, the dough is kneaded until it becomes smooth and elastic. After that, it is left to rise for about an hour in a warm place. Next, it is shaped and placed in the oven. Finally, the bread is baked for 30 minutes and left to cool. It is usually eaten fresh, with butter or olive oil.", 12),
], cando=['I can describe a process step by step.', 'I can use the passive and sequencers.', 'I can write about 100 words.'],
      checklist=['I used the passive voice for the steps.', 'I used sequencers (<i>first, then, after that, finally</i>).', 'The steps are in a logical order.', 'I wrote about 100 words.', 'I checked spelling and past participles.'], pre=MODEL)

# ------------------------------------------------------------------ 5.6
sheet(P + '06-review-module-5', *MOD, 'General Review', 'Module 5 Review — Passive &amp; Processes', 6,
      'This is the review of Module 5. It uses only lessons 5.1–5.5: the passive, <i>have / get something done</i>, processes and inventions.', [
    cloze('Grammar cloze', 'Complete with the passive or <i>have / get something done</i>.', [
        'This cheese [is made] (make) from local milk. It [is sold] (sell) in thirty countries. I [had] (have) my kitchen [renovated] (renovate) last year — it looks amazing now! The boxes [are delivered] (deliver) every Friday. We\'re going to [have] our car [serviced] (service) next week.'], stage='Grammar'),
    circle('Circle the correct form', None, [
        'This bridge {was built*|built} in 1932.', 'English {speaks|is spoken*} in many countries.', 'I {have|am having*} my hair cut tomorrow.', 'The email {was sent*|sent} yesterday.', 'She {got her car repaired*|got repaired her car}.', 'The telephone was invented {by*|from} Bell.']),
    match('Vocabulary: processes and inventions', 'Draw a line from each word to its meaning.', [
        ('raw materials', 'Basic materials before processing.'), ('manufactured', 'Made in a factory.'), ('inventor', 'Someone who creates something new.'), ('packaged', 'Put into boxes or containers.'), ('export', 'Send goods to another country.'), ('harvest', 'Collect a crop.')], stage='Vocabulary'),
    mcq('Mini-reading', 'Read the text. Circle A, B or C.', [
        ('What happens to the glass first?', ["It's melted", "It's collected and sorted", "It's shaped"], 1), ('What is the glass shaped into at the end?', ['New bottles', 'Windows', 'Boxes'], 0), ('How are the pieces melted?', ['At a very high temperature', 'In cold water', 'In the sun'], 0)], cols=1, stage='Reading and writing',
        pre=reading("First, glass bottles are collected and sorted by colour. Then, they are crushed into small pieces. After that, the pieces are melted at a very high temperature. Finally, the melted glass is shaped into new bottles.", head='How glass is recycled')),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('English speaks in many countries.', 'English is spoken in many countries.'), ('It was invented from Edison.', 'It was invented by Edison.'), ('I cut my hair at the hairdresser.', 'I have my hair cut at the hairdresser.'), ('The book was wrote by Cervantes.', 'The book was written by Cervantes.'),
        ('First of all, the dough mixes.', 'First, the dough is mixed.'), ('The coffee is send to shops.', 'The coffee is sent to shops.')]),
    order('Order the words', None, [
        ('was / This / built / bridge / in / 1932', 'This bridge was built in 1932.'), ('My / stolen / bike / was', 'My bike was stolen.'), ('had / We / painted / the / house', 'We had the house painted.'),
        ('made / Cheese / from / is / milk', 'Cheese is made from milk.'), ('Finally, / is / packaged / it', 'Finally, it is packaged.')]),
    write('A process', 'Write 3–4 sentences describing a simple process (e.g. how tea is made), using the passive voice.', 5,
          "First, tea leaves are picked by hand. Then, they are dried and rolled. After that, they are packaged and sent to shops around the world.", 8),
], cando=['I can use the passive and <i>have / get something done</i>.', 'I can use process vocabulary.', 'I can describe a process.'])
