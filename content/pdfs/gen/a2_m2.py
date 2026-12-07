import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../../scripts'))
from ws import *

I = "The exercises get harder step by step. Do them <strong>without</strong> looking at the lesson, then check the answer key and write your score in each box."
MOD = ('A2', 2, 'Describing &amp; Comparing')
P = 'a2/m2/'
TRAPS = '<strong>Watch out!</strong> '

# ------------------------------------------------------------------ 2.1
sheet(P + '01-grammar-comparatives', *MOD, 'Grammar', 'Comparative Adjectives', 1, I, [
    fill('Write the comparative', 'Write the comparative form. Watch the spelling.', [
        'small → [smaller]', 'big → [bigger]', 'happy → [happier]', 'modern → [more modern]', 'hot → [hotter]', 'expensive → [more expensive]', 'good → [better]', 'bad → [worse]',
        'far → [farther|further]', 'interesting → [more interesting]'], cols=2, stage='Warm-up',
         tip='<strong>Short adjectives</strong> +<i>er</i> (<i>smaller</i>; <i>big → bigger</i>; <i>happy → happier</i>). <strong>Long adjectives</strong> <i>more</i> + adjective. <strong>Irregular:</strong> <i>good → better, bad → worse</i>.'),
    sort('Which rule?', 'Write each adjective in the column of its comparative rule.', None, {
        '+ er': ['small', 'cheap'], 'double + er': ['big', 'hot'], 'y → ier': ['happy', 'easy'], 'more + adj': ['modern', 'interesting'], 'irregular': ['good', 'bad']}),
    fill('Compare using data', 'Complete the sentences with the comparative of the adjective in brackets.', [
        'Mount Everest (8,849 m) is much [higher] (high) than Mont Blanc (4,808 m).', 'The Nile (6,650 km) is a bit [longer] (long) than the Amazon (6,400 km).',
        'Tokyo (37 million people) is [bigger] (big) than Madrid (6.5 million).', 'A plane is [faster] (fast) than a train.', 'Diamonds are [more expensive] (expensive) than gold.',
        'Seville is [hotter] (hot) than Bilbao in summer.'], long=True, stage='Practice'),
    circle('Choose the correct form', None, [
        'This city is {more big|bigger*} than mine.', 'Winter is {colder*|more cold} than autumn here.', 'My English is {better*|gooder} than last year.', 'She is {taller*|more tall} than her brother.',
        'This book is {more interesting*|interestinger} than that one.', 'It is {more hot|hotter*} today than yesterday.', 'He is {taller than*|taller that} me.', 'My town is {more quiet|quieter*} than yours.']),
    order('Order the words', None, [
        ('bigger / is / than / Madrid / Valencia', 'Madrid is bigger than Valencia.'), ('more / is / a / bus / than / taxi / cheaper / The', 'The bus is cheaper than a taxi.'),
        ('much / is / The / quieter / countryside', 'The countryside is much quieter.'), ('than / more / This / exciting / is / film / that / one', 'This film is more exciting than that one.'), ('a / is / bit / Today / warmer', 'Today is a bit warmer.')]),
    rewrite('Make a comparison', 'Use the information to write a sentence with a comparative.', [
        ('Tom is 1.85 m. Ana is 1.65 m. (tall)', 'Tom is taller than Ana.'), ('A taxi costs €20. A bus costs €2. (expensive)', 'A taxi is more expensive than a bus.'), ('The train takes 2 hours. The bus takes 3. (fast)', 'The train is faster than the bus.'),
        ('My flat has 60 m². Yours has 90 m². (small)', 'My flat is smaller than yours.'), ('Today is 25°. Yesterday was 15°. (hot)', 'Today is hotter than yesterday.')], arrow=' →<br>', stage='Challenge'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('This city is more big than mine.', 'This city is bigger than mine.'), ('Winter is more cold than autumn here.', 'Winter is colder than autumn here.'), ('My English is gooder than last year.', 'My English is better than last year.'),
        ('She is taller that me.', 'She is taller than me.'), ('It is more better than before.', 'It is better than before.'), ('My brother is more old than me.', 'My brother is older than me.')],
            tip=TRAPS + 'Never use <i>more</i> with a short adjective (<i>bigger</i>, not <i>more big</i>), and use <i>than</i> (not <i>that</i> or <i>of</i>) to compare.'),
    write('Two places', 'Write 4 sentences comparing your city or town with another place. Use comparatives and <i>much / a bit</i>.', 5,
          'Madrid is much bigger than my town. My town is quieter than Madrid, but it is less exciting. The buses in Madrid are faster than in my town. Life in my town is a bit cheaper.', 8),
], cando=['I can make comparatives with <i>-er</i>, <i>more</i> and the irregular forms.', 'I can use <i>than</i>, <i>much</i> and <i>a bit</i>.', 'I can compare two places or things.'])

# ------------------------------------------------------------------ 2.2
sheet(P + '02-grammar-superlatives', *MOD, 'Grammar', 'Superlatives &amp; (not) as…as', 2, I, [
    fill('Write the superlative', 'Write the superlative form (<i>the …</i>).', [
        'tall → the [tallest]', 'beautiful → the [most beautiful]', 'big → the [biggest]', 'good → the [best]', 'bad → the [worst]', 'crowded → the [most crowded]', 'happy → the [happiest]', 'far → the [farthest|furthest]'],
         cols=2, stage='Warm-up', tip='<strong>the + -est</strong> (short) or <strong>the most</strong> + adjective (long). Irregular: <i>the best, the worst</i>.'),
    fill('World quiz', 'Complete with the superlative of the adjective in brackets.', [
        'The Nile is [the longest] (long) river in Africa.', 'Russia is [the biggest] (big) country in the world.', 'The Sahara is one of [the hottest] (hot) places on Earth.', 'Tokyo is [the most populated] (populated) city in the world.',
        'Everest is [the highest] (high) mountain on Earth.', 'The Vatican is [the smallest] (small) country in the world.'], long=True),
    match('World facts', 'Draw a line from each description to the correct answer.', [
        ('the longest river in Africa', 'the Nile'), ('the highest mountain in the world', 'Mount Everest'), ('the smallest country in the world', 'Vatican City'),
        ('the biggest ocean', 'the Pacific'), ('the biggest hot desert', 'the Sahara')], stage='Practice'),
    rewrite('(not) as … as', 'Rewrite each sentence using (not) as … as, keeping the same meaning.', [
        ('My town is smaller than the capital.', "The capital isn't as small as my town."), ('Paris and Rome are both very old.', 'Paris is as old as Rome.'),
        ('Winter here is colder than summer.', "Summer isn't as cold as winter."), ('A bus is cheaper than a taxi.', "A taxi isn't as cheap as a bus."), ('Tom and Ana are the same height.', 'Tom is as tall as Ana.')], arrow=' →<br>'),
    circle('Choose the correct form', None, [
        'It is {the most beautiful*|the beautifulest} place I know.', 'He is {taller than*|the tallest} his father.', 'This is {the best*|the most good} restaurant in town.', 'My flat isn\'t {as big as*|bigger as} yours.',
        'She is {the cleverer|the cleverest*} student in the class.', 'It is one of {the biggest cities*|the biggest city} in Spain.', 'Summer is {hotter than*|as hot} winter.', 'A car is {as fast as|faster than*} a bicycle.']),
    order('Order the words', None, [
        ('the / is / Everest / highest / mountain', 'Everest is the highest mountain.'), ('as / isn\'t / my / big / town / as / Madrid', "My town isn't as big as Madrid."),
        ('one / the / of / is / best / This / cities', 'This is one of the best cities.'), ('the / most / Which / is / city / expensive / ?', 'Which is the most expensive city?'), ('as / He / old / is / as / me', 'He is as old as me.')], stage='Challenge'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('It is the most big city in Spain.', 'It is the biggest city in Spain.'), ('She is the more tall in the class.', 'She is the tallest in the class.'), ('It is one of the best city.', 'It is one of the best cities.'),
        ('He is as tall than me.', 'He is as tall as me.'), ('This is the most good restaurant.', 'This is the best restaurant.'), ('It is the city more beautiful of Spain.', 'It is the most beautiful city in Spain.')],
            tip=TRAPS + 'After a superlative use <i>in</i> + place (<i>the biggest city <u>in</u> Spain</i>, not <i>of Spain</i>). <i>as … as</i> uses <i>as</i> twice (not <i>than</i>).'),
    write('Your country', 'Write 4 sentences about your country using superlatives (<i>the biggest city, the most beautiful place…</i>).', 5,
          'Madrid is the biggest city in Spain. The most beautiful place I know is the coast of Asturias. The food in Spain is some of the best in Europe. The hottest city in summer is Seville.', 8),
], cando=['I can make the superlative of short and long adjectives.', 'I can use <i>(not) as … as</i>.', 'I can compare more than two things with <i>the … in / of</i>.'])

# ------------------------------------------------------------------ 2.3
sheet(P + '03-vocabulary-geography', *MOD, 'Vocabulary', 'Geography, City vs Countryside &amp; Adjectives', 3, I, [
    match('Geography words', 'Draw a line from each word to its definition.', [
        ('valley', 'Low land between two hills or mountains.'), ('coast', 'The land next to the sea.'), ('island', 'Land with the sea all around it.'), ('forest', 'A large area covered with trees.'),
        ('desert', 'A dry, sandy area with very little rain.'), ('lake', 'A large area of water with land around it.')], stage='Warm-up'),
    sort('City or countryside?', 'Write each word in the correct column.', None, {
        'City': ['skyscraper', 'traffic', 'subway', 'nightlife'], 'Countryside': ['farm', 'field', 'cow', 'fresh air']}),
    wordsearch('Geography word search', 'Find the geography words in the grid.', ['desert', 'valley', 'coast', 'island', 'forest', 'river', 'lake', 'hill'], size=10, stage='Practice'),
    cross('Geography crossword', 'Complete the crossword.', [('DESERT', 3, 0, 'A'), ('ISLAND', 2, 2, 'D'), ('RIVER', 3, 4, 'D'), ('DUNE', 3, 0, 'D')],
          {'DESERT': 'A dry, sandy area with very little rain.', 'ISLAND': 'Land with the sea all around it.', 'RIVER': 'A long, flowing body of water.', 'DUNE': 'A hill of sand in the desert.'}),
    circle('Odd one out', 'Circle the word that doesn\'t belong.', [
        '{valley|mountain|hill|skyscraper*}', '{farm|field|cow|traffic*}', '{noisy|crowded|polluted|peaceful*}', '{river|lake|sea|desert*}', '{safe|friendly|quiet|dangerous*}', '{subway|bus|tractor*|taxi}'], sep=' — ', stage='Challenge'),
    fill('Adjectives for places', 'Complete each sentence with a word from the box.', [
        'Big cities are often very [crowded] — there are people everywhere.', 'There is a lot of traffic, so the air is [polluted].', 'I live in a small village. It is very [peaceful] and quiet.',
        'Living in the centre is [expensive]: flats cost a lot.', 'At night, this part of town is not [safe].', 'The streets are [noisy] because of the traffic.'],
         bank='crowded · polluted · peaceful · expensive · safe · noisy'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('There is a lot of contamination in big cities.', 'There is a lot of pollution in big cities.'), ('The ambient in my village is very relaxed.', 'The atmosphere in my village is very relaxed.'),
        ('There are many persons in the street.', 'There are many people in the street.'), ('I prefer the countryside because there is more quiet.', 'I prefer the countryside because it is quieter.'),
        ('The sea is very near of my house.', 'The sea is very near my house.')], tip=TRAPS + '<i>contaminación</i> = <i>pollution</i>; <i>ambiente</i> = <i>atmosphere</i>; <i>personas</i> = <i>people</i> (not <i>persons</i>).'),
    write('Your ideal place to live', 'Do you prefer the city or the countryside? Write 5 sentences with reasons. Use adjectives from the lesson.', 5,
          'I prefer the city because there is always something to do. It is more exciting than the countryside and public transport is better. However, it is noisier and more crowded. In the future I want to live in a small town near the coast, which is quiet and has fresh air.', 8),
], cando=['I can name landscape and geography words.', 'I can talk about advantages and disadvantages of city and countryside.', 'I can use adjectives to describe places.'])

# ------------------------------------------------------------------ 2.4
RT = reading("<strong>1. Marta</strong> wants a quiet, cheap holiday with beautiful nature and long walks. She doesn't like big crowds or expensive restaurants.", "<strong>2. Diego</strong> loves museums, art galleries and old buildings. He wants to learn about history, and he doesn't mind spending more money on entrance tickets.",
             "<strong>3. Lucia</strong> is travelling with her three young children. She needs a safe city with parks, playgrounds and not too much traffic.", "<strong>4. Hassan</strong> wants an exciting nightlife, lots of restaurants, and a modern, busy city with plenty to do at night.", head='Four travellers') + reading(
    "<strong>A. Rivertown</strong> — A small, peaceful town by a lake, surrounded by mountains. Very few tourists, low prices, and beautiful walking trails.", "<strong>B. Metropolis City</strong> — A huge modern city that never sleeps: bars, clubs and restaurants open until 4 am. Very busy and a bit expensive.",
    "<strong>C. Oldbridge</strong> — Famous for its museums, castles and a 1,000-year-old cathedral. A paradise for history lovers.", "<strong>D. Greenfield</strong> — A calm, family-friendly city with more parks than any other in the region, and almost no traffic in the centre.", head='Four cities')
sheet(P + '04-reading-three-cities', *MOD, 'Reading', 'Cities to Visit', 4,
      'Read about four travellers and four cities. Match each person\'s <strong>needs</strong> with the best city\'s <strong>offer</strong>. Then do the exercises.', [
    match('Which city for whom?', 'Draw a line from each person to the best city.', [('Marta', 'Rivertown'), ('Diego', 'Oldbridge'), ('Lucia', 'Greenfield'), ('Hassan', 'Metropolis City')], stage='Understanding'),
    tf('True or False?', None, [
        ('Rivertown is popular with tourists.', False, 'very few tourists'), ("Oldbridge's cathedral is very old.", True, None), ('Metropolis City is quiet at night.', False, 'it never sleeps'),
        ('Greenfield has a lot of parks.', True, None), ('Marta likes expensive restaurants.', False, "she doesn't"), ('Lucia is travelling alone.', False, 'with her three children'), ('Hassan wants a quiet holiday.', False, 'exciting nightlife'), ('Diego is interested in history.', True, None)]),
    mcq('Choose the correct answer', 'Circle A, B or C.', [
        ('Which city is the most expensive?', ['Rivertown', 'Metropolis City', 'Greenfield'], 1), ('Where can you find a very old cathedral?', ['Oldbridge', 'Greenfield', 'Rivertown'], 0),
        ('Why is Rivertown good for Marta?', ['It has big crowds', 'It is quiet, cheap and has walking trails', 'It has a lot of museums'], 1), ('Which city has the least traffic?', ['Greenfield', 'Metropolis City', 'Oldbridge'], 0)], cols=1),
    rewrite('Give reasons', 'Write TWO reasons for each choice.', [
        ('Why is Rivertown good for Marta?', "It is peaceful and cheap. It has walking trails and beautiful nature."), ('Why is Oldbridge good for Diego?', 'It has museums and castles. It is famous for history.'),
        ('Why is Greenfield good for Lucia?', 'It has many parks and almost no traffic. It is family-friendly.'), ('Why is Metropolis City good for Hassan?', 'It never sleeps. It has bars, clubs and restaurants open until 4 am.')], arrow=' →<br>', stage='Using the language'),
    rewrite('Find the word', 'Find a word or phrase <em>in the texts</em> with the same meaning.', [
        ('quiet and calm (a town) →', 'peaceful'), ('suitable for families →', 'family-friendly'), ('very big →', 'huge'), ('a path for walking in nature →', 'walking trail'), ('a lot of →', 'plenty of')], arrow=' '),
    fill('Compare the cities', 'Complete the sentences with the comparative or superlative of the adjective in brackets.', [
        'Rivertown is [quieter] (quiet) than Metropolis City.', 'Metropolis City is [more expensive] (expensive) than Rivertown.', 'Greenfield has [more] parks than any other city.',
        'Oldbridge is [older] (old) than the other cities.', 'Metropolis City is [the busiest] (busy) of the four cities.', 'Rivertown is [cheaper] (cheap) than Oldbridge.'], long=True),
    cloze('Summary', 'Complete the summary with words from the box.', [
        'Marta chooses [Rivertown] because it is quiet and [cheap]. Diego prefers [Oldbridge] for its museums. Lucia needs [Greenfield], a safe city with parks. Hassan wants nightlife, so Metropolis City is [best] for him. It is [busier] and more exciting than the other cities.'],
          bank='Rivertown · cheap · Oldbridge · Greenfield · best · busier'),
    write('Your choice', 'Which of the four cities do you prefer, and why? Write 4–5 sentences with comparatives.', 5,
          'I prefer Oldbridge because I love history. It is more interesting than the other cities for me. It is not as crowded as Metropolis City and it is cheaper. The cathedral is the most beautiful building. I want to visit it next summer.', 8),
], cando=['I can match people\'s needs with descriptions of places.', 'I can find reasons and information in a text.', 'I can use comparatives to give an opinion.'], pre=RT)

# ------------------------------------------------------------------ 2.5
sheet(P + '05-writing-compare-places', *MOD, 'Writing', 'Compare Two Places', 5,
      'Today you write a comparison of two places. Practise the three tools — comparatives, superlatives and <i>(not) as … as</i> — then plan and write.', [
    fill('Useful language', 'Complete each sentence with a comparative or superlative form, or <i>as</i>.', [
        'My hometown is much [quieter] (quiet) than the capital.', 'For me, it\'s [the most beautiful] (beautiful) place in my country.', 'Life there isn\'t [as] expensive [as] in the city.',
        'The capital is [bigger] (big) than my town.', 'My town is [the safest] (safe) place I know.', 'The beach is [as] crowded [as] the city centre in summer.'], long=True, stage='Warm-up'),
    circle('Comparative, superlative or as … as?', None, [
        'Barcelona is {bigger than*|the biggest} Valencia.', 'It is {more beautiful|the most beautiful*} city in Spain.', 'My village isn\'t {as noisy as*|noisier as} the city.', 'This is {better|the best*} restaurant I know.',
        'The countryside is {quieter than*|the quietest} the city.', 'Both flats are {as big as*|bigger than} each other.']),
    rewrite('Connect the ideas', 'Join the two sentences with the word in brackets.', [
        ('Madrid is big. Soria is small. (whereas)', 'Madrid is big, whereas Soria is small.'), ('Life in the city is exciting. It is expensive. (but)', 'Life in the city is exciting but expensive.'),
        ('The countryside is quiet. The city is noisy. (while)', 'The countryside is quiet while the city is noisy.'), ('I like the city. I prefer the coast. (but)', 'I like the city but I prefer the coast.'), ('The beach is lovely. There are many tourists. (however)', 'The beach is lovely; however, there are many tourists.')], stage='Practice'),
    order('Order the words', None, [
        ('than / My / bigger / flat / is / yours', 'My flat is bigger than yours.'), ('as / isn\'t / The / noisy / village / as / city / the', "The village isn't as noisy as the city."), ('most / It / the / beautiful / is / place', 'It is the most beautiful place.'),
        ('In / are / the / cheaper / countryside / prices', 'In the countryside prices are cheaper.'), ('However / the / is / city / expensive / more', 'However, the city is more expensive.')]),
    cloze('Model text', 'Complete the model text with words from the box.', [
        'Valencia and Madrid are very different. Madrid is [bigger] than Valencia and it has [more] museums. However, Valencia isn\'t [as] crowded as Madrid. In my opinion, Valencia is [the best] place to live because it has beaches and the weather is [better].'],
          bank='bigger · more · as · the best · better'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('Madrid is more big that Valencia.', 'Madrid is bigger than Valencia.'), ('Valencia is the more beautiful city of Spain.', 'Valencia is the most beautiful city in Spain.'), ('My town is so quiet like a village.', 'My town is as quiet as a village.'),
        ('The weather is more better in the south.', 'The weather is better in the south.'), ('It is the city more expensive.', 'It is the most expensive city.'), ('There are less cars than before.', 'There are fewer cars than before.')],
            stage='Challenge', tip=TRAPS + '<i>as quiet <u>as</u></i> (not <i>so … like</i>); <i>the most beautiful city <u>in</u> Spain</i>; <i>fewer</i> + plural noun, <i>less</i> + uncountable noun.'),
    grid('Plan your comparison', 'Choose two places you know and complete the notes.', ['Category', 'Place 1: ______', 'Place 2: ______'], [
        ['Size', '', ''], ['Atmosphere (quiet / busy)', '', ''], ['Cost of living', '', ''], ['Best thing about it', '', '']], 'Personal answers.', 8),
    write('Write your comparison', 'Write about 60 words comparing the two places from your notes. Use comparatives, superlatives and <i>(not) as … as</i>.', 8,
          'Seville and Bilbao are very different. Seville is hotter than Bilbao and it is also more crowded in summer. However, Bilbao isn\'t as sunny as Seville, but it is greener. In my opinion, Seville is the most beautiful city in Spain because of its old streets and its food.', 10),
], cando=['I can compare two places with comparatives, superlatives and <i>(not) as … as</i>.', 'I can connect ideas with <i>but, whereas, however</i>.', 'I can plan and write a 60-word comparison.'],
      checklist=['I used at least two comparatives with <i>than</i>.', 'I used one superlative with <i>the … in</i>.', 'I used <i>(not) as … as</i> once.', 'I connected ideas (<i>but, whereas, however</i>).', 'I wrote about 60 words and checked spelling.'])

# ------------------------------------------------------------------ 2.6
sheet(P + '06-review-module-2', *MOD, 'General Review', 'Module 2 Review — Describing &amp; Comparing', 6,
      'This is the review of Module 2. It uses only lessons 2.1–2.5: comparatives, superlatives, <i>(not) as … as</i>, geography and city / countryside vocabulary.', [
    cloze('Grammar cloze', 'Complete with a comparative, a superlative or <i>(not) as … as</i>.', [
        'Our new flat is [bigger] (big) than the old one, but it isn\'t [[as bright as]] (bright) the old one. This building is [the tallest] (tall) building on the street, and it\'s also [more modern] (modern) than the others. It isn\'t [as] cheap [as] our old flat, but it\'s [the most comfortable] (comfortable) place I\'ve ever lived in.'], stage='Grammar'),
    circle('Circle the correct form', None, [
        'This book is {more good|better*} than that one.', 'It is {the biggest*|the most big} city in Spain.', 'My town isn\'t {as noisy as*|more noisy than} the capital.', 'She is {tallest|the tallest*} in the class.',
        'Summer is {hotter that|hotter than*} winter.', 'It is one of {the best*|the better} restaurants in town.']),
    match('Vocabulary: geography and places', 'Draw a line from each word to its meaning.', [
        ('valley', 'Low land between hills.'), ('skyscraper', 'A very tall city building.'), ('farm', 'A place where animals and crops are raised.'), ('coast', 'Land next to the sea.'),
        ('desert', 'A dry, sandy area.'), ('traffic', 'Cars and buses on the roads.')], stage='Vocabulary'),
    sort('City or countryside?', 'Write each word in the correct column.', None, {'City': ['skyscraper', 'subway', 'nightlife'], 'Countryside': ['farm', 'cow', 'field']}),
    mcq('Mini-reading', 'Read the text. Circle A, B or C.', [
        ('Which neighbourhood is cheaper?', ['Northside', 'Southside', 'They are the same price'], 0), ('Which is better for families?', ['Northside', 'Southside', 'Neither'], 0),
        ('Which neighbourhood has better restaurants?', ['Northside', 'Southside', 'Both'], 1)], cols=1, stage='Reading and writing',
        pre=reading("Northside is quieter and cheaper than Southside, but Southside has better restaurants and more nightlife. For families, Northside is safer, with more parks. For young people who love going out, Southside is definitely the most exciting choice.", head='Two neighbourhoods')),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Write the correct sentence.', [
        ('This city is more big than mine.', 'This city is bigger than mine.'), ('It is the most good restaurant.', 'It is the best restaurant.'), ('He is as tall than me.', 'He is as tall as me.'),
        ('It is the city more beautiful of Spain.', 'It is the most beautiful city in Spain.'), ('There is a lot of contamination.', 'There is a lot of pollution.'), ('She is taller that me.', 'She is taller than me.')]),
    order('Order the words', None, [
        ('bigger / than / is / Mine / yours', 'Mine is bigger than yours.'), ('as / isn\'t / The / noisy / village / as / city / the', "The village isn't as noisy as the city."), ('most / is / the / It / expensive / street', 'It is the most expensive street.'),
        ('city / than / quieter / is / the / The / countryside', 'The countryside is quieter than the city.'), ('best / the / is / This / restaurant', 'This is the best restaurant.')]),
    write('Two neighbourhoods', 'Compare your neighbourhood with another one you know in 3–4 sentences. Use a comparative, a superlative and <i>(not) as … as</i>.', 5,
          'My neighbourhood is quieter than the city centre. It is not as crowded as the centre, but it has fewer shops. It is the safest place I know. The centre is more expensive than my street.', 10),
], cando=['I can use comparatives, superlatives and <i>(not) as … as</i>.', 'I can use geography and city / countryside vocabulary.', 'I can read and write short texts comparing places.'])
