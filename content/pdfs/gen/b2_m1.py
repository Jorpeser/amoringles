import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../../scripts'))
from ws import *

I = "The exercises get harder step by step. Work through them in order, using only what you have learned in the lesson."
MOD = ('B2', 1, 'Advanced Narrative')
P = 'b2/m1/'
TRAPS = '<strong>Watch out!</strong> '

# ------------------------------------------------------------------ 1.1
sheet(P + '01-grammar-narrative-tenses', *MOD, 'Grammar', 'Narrative Tenses — Past Perfect Simple vs Continuous', 1, I, [
    fill('Narrative tenses', 'Use the past simple, past continuous, past perfect simple or past perfect continuous of the verb in brackets.', [
        'By the time I arrived, the meeting [had already started] (already / start).', 'She [was walking] (walk) home when she suddenly remembered the keys.', 'He was exhausted because he [had been running] (run) for over an hour.',
        'We [had just sat] (just / sit) down when the fire alarm went off.', 'They [were chatting] (chat) quietly while the teacher wrote on the board.', 'When I got to the cinema, the film [had already begun] (already / begin).'], long=True, stage='Warm-up',
         tip='<strong>Past perfect</strong> = the earlier past (<i>had finished</i>). <strong>Past perfect continuous</strong> = an activity before a past moment, often with a visible result (<i>had been running</i>). <strong>Past continuous</strong> = background action. <strong>Past simple</strong> = main events.'),
    circle('Simple or continuous?', 'Choose the best form.', [
        'Her eyes were red because she {had cried|had been crying*}.', 'By midnight we {had finished*|had been finishing} all the work.', 'I {had read|had been reading*} for hours and my eyes hurt.', 'When he arrived, they {were already eating|already ate} — we were late.'.replace('{were already eating|already ate}', '{had already eaten*|were already eating}'),
        'She {had written|had been writing*} the report all morning when the system crashed.', 'He {had broken*|had been breaking} his leg, so he missed the match.'], stage='Practice'),
    rewrite('Order the events', 'Combine each pair of events into one sentence, using the past perfect for the earlier action.', [
        ('The train left. We arrived at the station five minutes later.', 'The train had left by the time we arrived at the station.'), ('She finished her degree. Then she moved abroad.', 'She moved abroad after she had finished her degree.'),
        ("He lost his phone. He didn't realise until that evening.", "He didn't realise until that evening that he had lost his phone."), ('I cooked dinner. The guests arrived.', 'I had cooked dinner before the guests arrived.')], arrow=' →<br>'),
    rewrite('Key-word transformation', 'Rewrite the sentence so that it has a similar meaning to the first one. Use the word in capitals. Do not change the word.', [
        ('She started learning Spanish three years ago and is still learning it. (BEEN)', 'She has been learning Spanish for three years. [alt: had been learning if past]'), ('I arrived at the station. The train had already left. (WHEN)', 'The train had already left when I arrived at the station.'),
        ('They were tired because they walked all day. (BEEN)', 'They were tired because they had been walking all day.'), ('It was my first time in Paris. (NEVER)', 'I had never been to Paris before.')], arrow=' →<br>', stage='Challenge'),
    rewrite('Error correction', 'Each sentence has one mistake with a narrative tense. Rewrite it correctly.', [
        ('She had been arrived before we got there.', 'She had arrived before we got there.'), ('We were waited for an hour when the bus finally came.', 'We had been waiting for an hour when the bus finally came.'), ('He has been reading for two hours when the phone rang.', 'He had been reading for two hours when the phone rang.'),
        ('When I got home, the children already went to bed.', 'When I got home, the children had already gone to bed.'), ('I was knowing him for years before we met.', 'I had known him for years before we met.')], arrow=' →<br>'),
    cloze('Narrative cloze', 'Complete the story with the correct narrative tense of the verbs in brackets.', [
        'Clara [was driving] (drive) to work when she [noticed] (notice) that she [had left] (leave) her wallet at home. She [had been looking] (look) forward to this meeting for weeks, so she [decided] (decide) to turn back. By the time she [reached] (reach) the office, the meeting [had already started] (already / start).']),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Correct it.', [
        ('I was living there since 2010 when I met him.', 'I had been living there since 2010 when I met him.'), ('When I arrived, she was already left.', 'When I arrived, she had already left.'), ('He told me he was visiting Rome twice.', 'He told me he had visited Rome twice.'),
        ('After I had finished, I was going home.', 'After I had finished, I went home.'), ('I was tired because I worked all day.', 'I was tired because I had been working all day.')],
            tip=TRAPS + 'In Spanish the pluscuamperfecto is often replaced by the imperfect. In English, an action <strong>before</strong> the past moment needs the <strong>past perfect</strong>.'),
    write('Continue the story', 'Write 3–4 sentences continuing this story, using at least two different narrative tenses: <i>"By the time Marta reached the airport, her flight had already been called."</i>', 5, '', 0),
])

# ------------------------------------------------------------------ 1.2
sheet(P + '02-grammar-used-to-would', *MOD, 'Grammar', 'used to vs would for Past Habits', 2, I, [
    circle('used to or would?', 'Choose the option(s) that are possible. Remember: <i>would</i> cannot describe past states.', [
        'When I was a child, I {used to|would*} be terrified of the dark. (state)'.replace('{used to|would*}', '{used to*|would}'), 'Every summer, we {used to|would} visit my grandparents\' farm. (both possible)', 'She {used to*|would} have really long hair before she cut it. (state)',
        'My father {used to|would} tell us stories before bed every night. (both possible)', 'I {used to*|would} own a bike, but I sold it. (state)', 'Every morning my grandfather {used to|would} walk the dog. (both possible)'], stage='Warm-up',
           tip='<strong>used to</strong> = past habits <em>and</em> states. <strong>would</strong> = repeated past actions only (no states: <i>be, have, know, believe, own, live</i>). Be + used to + -ing = accustomed.'),
    fill('Complete with used to or would', 'Write <i>used to</i> or <i>would</i> (if both are possible, write both).', [
        'I [used to] live in a small village before I moved to the city.', 'Every Friday, my grandmother [would|used to] bake fresh bread for the whole family.', 'He [used to] own a motorbike, but he sold it years ago.', 'Every summer, we [would|used to] go to the coast.',
        'She [used to] be very shy, but now she loves talking.', 'He [would|used to] always say hello to everybody.'], long=True),
    rewrite('Correct the mistake', 'Each sentence uses <i>would</i> incorrectly for a state. Rewrite with <i>used to</i>.', [
        ('She would be very shy as a teenager.', 'She used to be very shy as a teenager.'), ('They would have a dog when they were younger.', 'They used to have a dog when they were younger.'), ('I would believe in magic when I was small.', 'I used to believe in magic when I was small.'),
        ('He would live in Paris before moving to Rome.', 'He used to live in Paris before moving to Rome.'), ('We would know everyone in the village.', 'We used to know everyone in the village.')], arrow=' →<br>', stage='Practice'),
    rewrite('Key-word transformation', 'Rewrite the sentence so that it has a similar meaning to the first one. Use the word in capitals. Do not change the word.', [
        ('He doesn\'t smoke now, but he did in the past. (USED)', 'He used to smoke.'), ("I'm not accustomed to getting up early. (USED)", "I'm not used to getting up early."), ("Did you often play outside as a child? (WOULD)", 'Would you often play outside as a child?'),
        ('She no longer lives in London. (USED)', 'She used to live in London.')], arrow=' →<br>', stage='Challenge'),
    circle('used to, be used to or get used to?', None, [
        'I {used to|am used to*|get used to} the noise now — it doesn\'t bother me.', 'We {used to*|are used to|got used to} live in the countryside.', 'It took her months to {used to|be used to|get used to*} the new job.', 'He\'s {used to*|used to|getting used} cooking for a large family.'], cols=1),
    cloze('Childhood memory', 'Complete with <i>used to</i> or <i>would</i> (both where possible) and the correct form of the verb.', [
        'When I was little, my family [used to] live by the sea. Every morning my father [would|used to] take us for a swim before school. I [used to] be afraid of deep water, but he [would|used to] hold my hand until I felt safe.']),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Correct it.', [
        ('I used to going to the beach every summer.', 'I used to go to the beach every summer.'), ('Did you used to play football?', 'Did you use to play football?'), ("I'm not use to the cold.", "I'm not used to the cold."), ('When I was a child, I would to play outside.', 'When I was a child, I would play outside.'),
        ("I didn't used to like fish.", "I didn't use to like fish.")], tip=TRAPS + 'Spanish <i>solía</i> ≈ <i>used to</i>. After <i>didn\'t / did</i> use <i>use to</i>. <i>be used to</i> + -ing means "accustomed".'),
    write('Your childhood', 'Write 3–4 sentences about your childhood habits and states, using <i>used to</i> and <i>would</i> correctly.', 5, '', 0),
])

# ------------------------------------------------------------------ 1.3
sheet(P + '03-vocabulary-storytelling', *MOD, 'Vocabulary', 'Storytelling Vocabulary', 3, I, [
    match('Term and definition', 'Draw a line from each term to its definition.', [
        ('plot twist', 'An unexpected turn of events in the plot.'), ('flashback', 'A scene that jumps back to an earlier time.'), ('climax', 'The most intense, exciting point of a story.'), ('cliffhanger', 'An ending that leaves the audience in suspense.'),
        ('foreshadowing', 'Hints about what will happen later.'), ('resolution', 'The part where the problems are solved.')], stage='Warm-up'),
    fill('Complete with a storytelling word', 'Use a word from the box.', [
        'The [protagonist] of the novel is a young detective in 1920s Paris.', 'The story is told by a first-person [narrator] who later turns out to be unreliable.', 'The strange noise in chapter one is an example of [foreshadowing] — it hints at the danger to come.',
        'The [setting] of the story — a small coastal town — feels almost like a character itself.', 'The [antagonist] tries to stop the hero at every step.', 'The film ends on a [cliffhanger].'], long=True, bank='protagonist · narrator · foreshadowing · setting · antagonist · cliffhanger'),
    circle('Odd one out', 'Circle the word that does not belong.', [
        '{protagonist|narrator|climax*|antagonist}', '{flashback|plot twist|cliffhanger|setting*}', '{suspense|tension|thrill|resolution*}', '{gripping|moving|predictable*|thrilling}', '{plot|storyline|narrative|audience*}'], sep=' — ', stage='Practice'),
    wordsearch('Story word search', 'Find the words in the grid.', ['plot', 'climax', 'narrator', 'setting', 'suspense', 'twist', 'villain', 'theme'], size=13),
    cross('Story crossword', 'Complete the crossword.', [('PROTAGONIST', 0, 0, 'A'), ('PLOT', 0, 0, 'D'), ('OUTCOME', 0, 2, 'D'), ('AUDIENCE', 0, 4, 'D'), ('IRONY', 0, 8, 'D'), ('TENSION', 0, 10, 'D')],
          {'PROTAGONIST': 'The main character of a story.', 'PLOT': 'The events that make up a story.', 'OUTCOME': 'The result at the end.', 'AUDIENCE': 'The people watching a film or play.', 'IRONY': 'When the opposite of what is expected happens.', 'TENSION': 'A feeling of nervous excitement in a story.'}, stage='Challenge'),
    rewrite('Make the sentence more vivid', 'Rewrite each sentence using a more precise or advanced storytelling expression.', [
        ('The film had a surprise in the story.', 'The film had an unexpected plot twist.'), ('The story ended and we wanted to know more.', 'The story ended on a cliffhanger.'), ('The writer showed the character\'s past with a scene.', 'The writer used a flashback to show the character\'s past.'),
        ('The best part of the film is at the end.', 'The climax of the film comes at the end.')], arrow=' →<br>'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Correct it.', [
        ('The film has a very good argument.', 'The film has a very good plot.'), ('The personages are well developed.', 'The characters are well developed.'), ('The story pass in Paris.', 'The story takes place in Paris.'), ('The film is based in a true story.', 'The film is based on a true story.'),
        ('I assisted to the premiere.', 'I attended the premiere.')], tip=TRAPS + 'False friends: <i>argumento</i> = <i>plot</i> (not <i>argument</i>); <i>personaje</i> = <i>character</i>; <i>pasar</i> = <i>take place</i>.'),
    write('Describe a favourite story', 'Using at least three words from this lesson, describe the plot of a book or film you love (4–5 sentences).', 5, '', 0),
])

# ------------------------------------------------------------------ 1.4
RT = reading("By the time Elena found the old shoebox in her mother's attic, she had almost forgotten it existed. Inside were dozens of photographs, curling at the edges, and one in particular caught her eye: a young woman standing outside a café she didn't recognise, laughing at something outside the frame. It took her a moment to realise the woman was her mother — decades younger, and happier than Elena had ever seen her.",
             "She had always assumed her mother's quiet, careful nature had simply always been there, a permanent feature rather than something that had developed over time. This photograph suggested otherwise. Elena turned the photo over. On the back, in handwriting she didn't recognise, someone had written a date and a single word: \"Before.\"",
             "Before what, she wondered? She had spent her whole life believing she knew her mother completely, and yet this small piece of card was quietly suggesting she barely knew her at all. She sat down on the dusty floor of the attic, photograph in hand, and realised she wasn't going to leave until she had found every answer that box could give her.", head='The Last Photograph')
sheet(P + '04-reading-fce-part5', *MOD, 'Reading', 'FCE Reading Part 5 — The Last Photograph', 4,
      'Read the text. In FCE Part 5, questions test <strong>inference</strong> and <strong>the writer\'s attitude</strong>, not just facts. Choose the best answer, then find the words in the text that prove it.', [
    mcq('Reading Part 5 — questions 1–4', 'Circle A, B, C or D.', [
        ('How does Elena feel when she first sees the photograph of her mother?', ['Angry', 'Surprised', 'Bored', 'Frightened'], 1), ("What had Elena previously assumed about her mother's personality?", ['That it had always been the same', 'That it changed constantly', 'That her mother hid it on purpose', "That it wasn't genuine"], 0),
        ('What effect does the word "Before" have on Elena?', ['It confirms what she already knew', 'It makes her curious and uncertain', 'It frightens her deeply', 'It makes her angry at her mother'], 1), ('What does the final paragraph suggest about Elena?', ['She plans to give up on the mystery', "She's determined to learn more", 'She already knows the full story', 'She regrets finding the box'], 1)], cols=1, stage='Exam questions'),
    rewrite('Evidence from the text', 'For each answer above, copy the words in the text that support it.', [
        ('Question 1', 'e.g. "It took her a moment to realise the woman was her mother — decades younger, and happier than Elena had ever seen her."'), ('Question 2', 'e.g. "She had always assumed her mother\'s quiet, careful nature had simply always been there."'),
        ('Question 3', 'e.g. "Before what, she wondered?"'), ('Question 4', 'e.g. "she wasn\'t going to leave until she had found every answer."')], arrow=' → '),
    rewrite('Vocabulary in context', 'Find a word or phrase in the text with the same meaning.', [
        ('Bending slightly at the edges, as old paper does →', 'curling'), ('Something permanent, always present →', 'a permanent feature'), ('Understand suddenly →', 'realise'), ('Almost not at all →', 'barely')], arrow=' ', stage='Practice'),
    fill('Narrative tenses in the text', 'Complete with the correct form, as in the text.', [
        'By the time Elena found the box, she [had almost forgotten] (almost / forget) it existed.', 'She [had always assumed] (always / assume) her mother was quiet by nature.', 'Someone [had written] (write) a date on the back.', 'She [had spent] (spend) her whole life believing she knew her mother.'], long=True),
    tf('Right, Wrong or Doesn\'t say?', None, [
        ('Elena found the shoebox in her own house.', False, "in her mother's attic"), ('The woman in the photograph is laughing.', True, None), ('Elena recognised the café.', False, "she didn't recognise it"), ('Elena\'s mother is still alive.', False, "doesn't say"),
        ('Elena recognises the handwriting on the back.', False, "she didn't recognise it")]),
    rewrite('Inference', 'Answer in your own words (one or two sentences).', [
        ('What does the writer suggest Elena used to think about her mother?', 'That her mother had always been quiet and careful.'), ('Why is the word "Before" important?', 'It suggests that her mother had a different life before, which Elena does not know.'),
        ('What do you think Elena will do next?', 'She will look through the rest of the box to find out about her mother.')], arrow=' →<br>', stage='Challenge'),
    write('Continue the text', 'Write 4–5 sentences continuing the story. Use at least two different narrative tenses.', 5, '', 0),
])

# ------------------------------------------------------------------ 1.5
TASK = '<div class="reading-text"><p><strong>Task.</strong> You have seen this announcement in an international short-story magazine:</p><p><strong>Send us your stories!</strong><br>Your story must begin with the following sentence:<br><em>"The letter had been sitting on the kitchen table for three days before anyone opened it."</em></p><p>Write your story in about 140–190 words.</p></div>'
sheet(P + '05-writing-story', *MOD, 'Writing', 'Writing a Story (FCE)', 5,
      'Today you write an FCE-style story. <strong>Read the task first</strong> — your story must begin with the given sentence. Plan carefully, then write 140–190 words.', [
    match('Story structure', 'Draw a line from each part of a story to its function.', [
        ('Opening', 'sets the scene and introduces characters'), ('Build-up', 'events develop and tension grows'), ('Climax', 'the most exciting moment'), ('Resolution', 'how the problem ends')], stage='Warm-up'),
    fill('Narrative linkers', 'Complete with <i>As soon as, Just then, By the time, Suddenly, Eventually, Meanwhile</i>.', [
        '[By the time] I reached the station, the train had left.', '[As soon as] she opened the letter, she began to cry.', 'He was reading the news. [Meanwhile], his wife was cooking.', '[Just then] the phone rang.',
        '[Suddenly], the lights went out.', '[Eventually], they found the answer.'], long=True),
    rewrite('Improve the sentence', 'Rewrite each sentence using the structure in brackets.', [
        ('She read the letter. She cried. (As soon as)', 'As soon as she read the letter, she cried.'), ('He had been waiting for hours. The train arrived. (By the time)', 'By the time the train arrived, he had been waiting for hours.'),
        ('They were talking. The door opened. (when)', 'They were talking when the door opened.'), ('She had never seen it before. She opened it. (never)', 'She opened it, although she had never seen it before.')], arrow=' →<br>', stage='Practice'),
    circle('Choose the better narrative tense', None, [
        'Someone {opened|had opened*} the door and left the room by the time I got there.', 'I {was walking*|had walked} home when I saw a strange light.', 'The letter {sat|had been sitting*} on the table for three days.', 'She {had never read|never read} such a strange letter before.*'.replace('*','',1)], cols=1),
    rewrite('Plan your story', 'Write notes (words, not sentences).', [
        ('Who is in the story?', ''), ('Where and when?', ''), ("What's in the letter?", ''), ('What happens after it is opened?', ''), ('How does the story end?', '')], arrow=' ', stage='Challenge'),
    rewrite('Narrative language', 'Before you write, note down two narrative tenses and two time connectors you will use.', [
        ('Tenses:', ''), ('Connectors:', '')], arrow=' '),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Correct it.', [
        ('When I opened the letter I was knowing that something was wrong.', 'When I opened the letter I knew that something was wrong.'), ('She was crying since she read it.', 'She had been crying since she had read it. / She cried when she read it.'),
        ('It was a dark night and the wind blowed.', 'It was a dark night and the wind was blowing.'), ('Suddenly I was hearing a noise.', 'Suddenly I heard a noise.')]),
    write('Write your story', 'Write your story for the task above (140–190 words). Include a clear structure: opening, build-up, climax and resolution.', 14, '', 0),
], pre=TASK)

# ------------------------------------------------------------------ 1.6
sheet(P + '06-review-module-1', *MOD, 'General Review', 'Module 1 Review — Advanced Narrative', 6,
      'This is the review of Module 1. It uses only lessons 1.1–1.5: narrative tenses, <i>used to / would</i>, storytelling vocabulary and story writing.', [
    fill('Grammar cloze', 'Complete with narrative tenses or <i>used to / would</i>.', [
        'When I was young, I [used to] spend every summer at my aunt\'s house.', 'She [would] tell us ghost stories every night before bed.', 'One night, we [were sitting] (sit) around the fire when she suddenly stopped mid-sentence.', 'By that point, she [had already told] (already / tell) us three stories.',
        'We [had been listening] (listen) for almost two hours.', 'She said she [had heard] (hear) something outside.'], long=True, stage='Grammar'),
    circle('Choose the correct form', None, [
        'When I got there, they {already left|had already left*}.', 'She {would|used to*} be very shy.', 'I {had been waiting|waited*} for an hour when the bus finally arrived.'.replace('{had been waiting|waited*}','{had been waiting*|waited}'), 'Every summer we {would*|were} go to the beach.', 'He was tired because he {worked|had been working*} all night.']),
    match('Vocabulary: storytelling', 'Draw a line from each word to its meaning.', [
        ('cliffhanger', 'A suspenseful ending.'), ('protagonist', 'The main character.'), ('flashback', 'A scene from an earlier time.'), ('climax', 'The most intense point.'), ('plot twist', 'A surprising change.'), ('setting', 'Where and when a story happens.')], stage='Vocabulary'),
    mcq('Mini-reading', 'Read the text. Circle A, B or C.', [
        ('What did the grandfather do every morning?', ['Write letters', 'Read the newspaper', 'Go for a walk'], 1), ('How long had this habit lasted?', ['Ten years', 'Thirty years', 'Over sixty years'], 2), ('When did the habit start?', ['When he was young', 'When he retired', "When he was ill"], 0)], cols=1, stage='Reading',
        pre=reading("My grandfather would always read the newspaper cover to cover every morning, a habit he'd kept since he was a young man. By the time he passed away, he had read the paper every single day for over sixty years.", head='An old habit')),
    rewrite('Key-word transformation', 'Rewrite the sentence so that it has a similar meaning to the first one. Use the word in capitals. Do not change the word.', [
        ("He doesn't smoke now, but he did in the past. (USED)", 'He used to smoke.'), ('I arrived. The film had already started. (WHEN)', 'The film had already started when I arrived.'), ('They were tired because they walked all day. (BEEN)', 'They had been walking all day.')], arrow=' →<br>'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Correct it.', [
        ('When I arrived, she was already left.', 'When I arrived, she had already left.'), ('Did you used to play football?', 'Did you use to play football?'), ('I would be shy as a child.', 'I used to be shy as a child.'), ('The film has a good argument.', 'The film has a good plot.')]),
    write('Childhood memory', 'Write 3–4 sentences about a childhood memory, using at least one narrative tense and <i>used to</i> or <i>would</i>.', 5, '', 0),
])
