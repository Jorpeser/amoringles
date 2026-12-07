import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../../scripts'))
from ws import *

I = "The exercises get harder step by step. Work through them in order, using only what you have learned in the lesson."
MOD = ('B2', 4, 'Advanced Passive &amp; Causative')
P = 'b2/m4/'
TRAPS = '<strong>Watch out!</strong> '
KWR = 'Rewrite the sentence so that it has a similar meaning to the first one. Use the word in capitals. Do not change the word.'

# ------------------------------------------------------------------ 4.1
sheet(P + '01-grammar-passive-all-tenses', *MOD, 'Grammar', 'Passive Voice — All Tenses', 1, I, [
    rewrite('Transform into the passive', 'Rewrite each sentence in the passive. Keep the same tense.', [
        ('They are building a new bridge.', 'A new bridge is being built.'), ('Someone had already fixed the printer.', 'The printer had already been fixed.'), ('They will announce the results tomorrow.', 'The results will be announced tomorrow.'),
        ('Scientists have discovered a new species.', 'A new species has been discovered.'), ('They were repairing the road when the accident happened.', 'The road was being repaired when the accident happened.')], arrow=' →<br>', stage='Warm-up',
            tip='<strong>Passive</strong> = be + past participle in any tense: is built · was built · is being built · was being built · has been built · had been built · will be built · will have been built · must be built.'),
    fill('Complete with the correct passive tense', 'Use the passive of the verb in brackets.', [
        'This bridge [was built] (build) in 1932 and [is still used] (still / use) today.', 'By next year, the new stadium [will have been completed] (complete).', 'The documents [are being signed] (sign) right now, so please wait.',
        'The injured man [was taken] (take) to hospital last night.', 'The results [have just been announced] (just / announce).', 'The old theatre [is going to be demolished] (demolish).'], long=True),
    circle('Choose the correct passive', None, [
        'The report {was written*|has written} by the finance team last week.', 'The building {was being built|is being built*} at the moment.', 'The suspect {has been arrested*|has arrested} by the police.', 'By 2030, the road {will have been finished*|will be finished}.',
        'The window {must be repaired*|must repair} immediately.', 'The party {had been cancelled*|has been cancelling} before we arrived.'], stage='Practice'),
    rewrite('Key-word transformation', KWR, [
        ('They are repairing the lift. (BEING)', 'The lift is being repaired.'), ('Someone has stolen my bike. (BEEN)', 'My bike has been stolen.'), ('They will have finished the work by Friday. (BEEN)', 'The work will have been finished by Friday.'), ('The company employs 500 people. (EMPLOYED)', '500 people are employed by the company.')], arrow=' →<br>', stage='Challenge'),
    rewrite('Error correction', 'Each sentence has one mistake. Rewrite it correctly.', [
        ('The report is wrote by the finance team.', 'The report is written by the finance team.'), ('The building was being build when the storm hit.', 'The building was being built when the storm hit.'), ('The cake has been ate by the dog.', 'The cake has been eaten by the dog.'),
        ('The road is been repaired.', 'The road is being repaired.'), ('The results will announce tomorrow.', 'The results will be announced tomorrow.')], arrow=' →<br>'),
    rewrite('Active or passive?', 'Rewrite in the more natural form: the passive without <i>by</i> when the agent is unknown or unimportant.', [
        ('Someone broke into the shop last night.', 'The shop was broken into last night.'), ('They speak Spanish in 20 countries.', 'Spanish is spoken in 20 countries.'), ('People have built thousands of new houses.', 'Thousands of new houses have been built.'),
        ('The police are questioning two suspects.', 'Two suspects are being questioned.')], arrow=' →<br>'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Correct it.', [
        ('It is been built by a famous architect.', 'It was built / has been built by a famous architect.'), ('The house is building now.', 'The house is being built now.'), ('This is spoken English here.', 'English is spoken here.'), ('It was made from Picasso.', 'It was made by Picasso.'),
        ('The window has been breaking.', 'The window has been broken.')], tip=TRAPS + 'Spanish <i>se está construyendo</i> = <i>is being built</i>. Use <i>by</i> for the agent. Passive needs the past participle (not <i>-ing</i>).'),
    write('A process you know', 'Write 3 passive sentences, in different tenses, about something being built, made or organised in your city or workplace.', 4, '', 0),
])

# ------------------------------------------------------------------ 4.2
sheet(P + '02-grammar-impersonal-passive-causative', *MOD, 'Grammar', 'Impersonal Passive (it is said…) &amp; Advanced Causative', 2, I, [
    rewrite('Impersonal passive', 'Rewrite each general belief or rumour using an impersonal passive. Keep the same reporting verb.', [
        ('People believe the house is haunted.', 'The house is believed to be haunted. / It is believed that the house is haunted.'), ('People say the CEO is planning to resign.', 'The CEO is said to be planning to resign.'), ('Experts think the economy will improve next year.', 'The economy is thought to improve next year. / It is thought that the economy will improve.'),
        ('They believe the thieves left the country.', 'The thieves are believed to have left the country.'), ('People say he was a spy.', 'He is said to have been a spy.')], arrow=' →<br>', stage='Warm-up',
            tip='<strong>Impersonal passive</strong>: <i>It is said that…</i> or <i>Subject + is said to + infinitive</i> (<i>to have + pp</i> for earlier events). <strong>Causative</strong>: <i>have / get + object + past participle</i>; negative or bad experiences too: <i>He had his passport stolen.</i>'),
    fill('Causative', 'Complete with the correct form of <i>have / get</i> and the past participle.', [
        'I need to [have] my car [serviced] (service) before the trip.', 'She [had] her wedding dress [made] (make) by a local designer.', 'We\'re going to [have] the kitchen [renovated] (renovate) next month.', 'He [had] his passport [stolen] (steal) while he was travelling.',
        'I\'m [getting] my eyes [tested] (test) tomorrow.', 'She\'s had her hair [cut] (cut) twice this month.'], long=True),
    circle('Choose the correct form', None, [
        'The CEO {is said to resign|is said to be resigning*}.', 'She {had her hair cut*|had cut her hair} yesterday.', "He {is believed|believes} to be in Spain.", 'It {says|is said*} that the company will merge.', 'I {had stolen my wallet|had my wallet stolen*} on the train.', 'The suspect {is thought to have escaped*|is thought escaping}.'], stage='Practice'),
    rewrite('Key-word transformation', KWR, [
        ('People say the museum is the oldest in Europe. (SAID)', 'The museum is said to be the oldest in Europe.'), ('Someone stole her bag on the bus. (HAD)', 'She had her bag stolen on the bus.'), ('They believe he left the country. (BELIEVED)', 'He is believed to have left the country.'),
        ('A mechanic is repairing my car at the moment. (HAVING)', 'I am having my car repaired at the moment.')], arrow=' →<br>', stage='Challenge'),
    rewrite('Error correction', 'Each sentence has one mistake. Rewrite it correctly.', [
        ('It says that the company will merge with a rival.', 'It is said that the company will merge with a rival.'), ('She had her hair to cut yesterday.', 'She had her hair cut yesterday.'), ('He is said that he is a millionaire.', 'He is said to be a millionaire. / It is said that he is a millionaire.'),
        ('I got stolen my phone.', 'I got my phone stolen.'), ('The painting is thought being a fake.', 'The painting is thought to be a fake.')], arrow=' →<br>'),
    match('Rumour or service?', 'Draw a line from each sentence to its type.', [
        ('The minister is believed to have resigned.', 'impersonal passive (rumour)'), ('I had my laptop repaired.', 'causative (service)'), ('He had his car stolen.', 'causative (bad experience)'), ('It is thought that prices will rise.', 'impersonal passive (belief)'), ('She is said to speak six languages.', 'impersonal passive (reputation)')]),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Correct it.', [
        ('It is said that he to be rich.', 'He is said to be rich.'), ('I cut my hair at the hairdresser.', 'I have my hair cut at the hairdresser.'), ('They say that is a spy.', 'He is said to be a spy. / They say he is a spy.'), ('I have repaired the computer yesterday.', 'I had the computer repaired yesterday.'), ('He is known that he is honest.', 'He is known to be honest.')],
            tip=TRAPS + 'Spanish <i>dicen que es…</i> → <i>he is said to be…</i>. For services: <i>have / get something done</i> (not <i>do something</i>).'),
    write('Rumours and services', 'Write one sentence with an impersonal passive (a rumour or general belief) and one with the causative (something you had done for you), then one more of each.', 4, '', 0),
])

# ------------------------------------------------------------------ 4.3
sheet(P + '03-vocabulary-news-services', *MOD, 'Vocabulary', 'News &amp; Services', 3, I, [
    match('Term and definition', 'Draw a line from each term to its definition.', [
        ('merger', 'When two companies join to become one.'), ('spokesperson', 'Someone who speaks officially for an organisation.'), ('outsource', 'To pay another company to do a task for you.'), ('press release', 'An official statement given to journalists.'),
        ('subscription', 'A regular payment for a service.'), ('maintenance', 'Regular work to keep something in good condition.')], stage='Warm-up'),
    fill('News and services words', 'Use a word from the box.', [
        'I need to have my roof [renovated] before winter.', 'The company offers a monthly [subscription] for unlimited streaming.', 'They [deliver] groceries straight to your door.', 'Regular [maintenance] keeps the machines running smoothly.', 'A [spokesperson] confirmed the news.',
        'The company decided to [outsource] its customer service.'], long=True, bank='renovated · subscription · deliver · maintenance · spokesperson · outsource'),
    circle('Odd one out', None, [
        '{merger|spokesperson|press release|flashback*}', '{renovate|outsource|deliver|protagonist*}', '{headline|bulletin|broadcast|invoice*}', '{customer|client|consumer|manager*}', '{repair|service|maintain|damage*}'], sep=' — ', stage='Practice'),
    wordsearch('Business word search', 'Find the words in the grid.', ['merger', 'invoice', 'client', 'service', 'deliver', 'repair', 'bulletin', 'report'], size=13),
    cross('Business crossword', 'Complete the crossword.', [('MAINTENANCE', 0, 0, 'A'), ('MERGER', 0, 0, 'D'), ('INVOICE', 0, 2, 'D'), ('TENANT', 0, 4, 'D'), ('NOTICE', 0, 6, 'D'), ('NETWORK', 0, 8, 'D'), ('EMPLOYEE', 0, 10, 'D')],
          {'MAINTENANCE': 'Regular work to keep something in good condition.', 'MERGER': 'The joining of two companies.', 'INVOICE': 'A bill that lists goods or services and their cost.', 'TENANT': 'A person who rents a flat or house.', 'NOTICE': 'A written announcement on a wall.', 'NETWORK': 'A group of connected people or computers.', 'EMPLOYEE': 'A person who works for a company.'}, stage='Challenge'),
    rewrite('Formal register', 'Rewrite each sentence using a more formal word or structure.', [
        ('They are going to join with another company.', 'The company is to merge with another.'), ('We pay another company to do our cleaning.', 'Our cleaning is outsourced.'), ('The boss said no to the plan.', 'The management rejected the proposal.'), ('The company said the news was true.', 'A spokesperson confirmed the news.')], arrow=' →<br>'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Correct it.', [
        ('I sent the invoice to the costumer.', 'I sent the invoice to the customer.'), ('The enterprise is in the centre of the city.', 'The company is in the city centre.'), ('The news is very interesting. I read them yesterday.', 'The news is very interesting. I read it yesterday.'), ('He is in charge of the maintenance of the building.', 'He is in charge of maintaining the building.'),
        ('I have a subscription of this magazine.', 'I have a subscription to this magazine.')], tip=TRAPS + '<i>empresa</i> = <i>company</i> / <i>business</i> (not <i>enterprise</i>). <i>news</i> is uncountable and singular. <i>customer</i> (not <i>costumer</i>).'),
    write('A service you use', 'Describe a service you have had done recently (a repair, a delivery, etc.). Use the causative and at least two words from this lesson (4–5 sentences).', 5, '', 0),
])

# ------------------------------------------------------------------ 4.4
RT = reading("<strong>Notice to All Residents — Building Maintenance Schedule</strong>",
             "Residents are advised that essential maintenance work will be carried out on the building's water supply between Monday 14th and Wednesday 16th. During this period, water may be temporarily disrupted between the hours of 9 am and 1 pm each day. It is recommended that residents store sufficient water for use during these hours.",
             "The management office has been informed of the schedule and will be available to answer any queries. Alternative arrangements can be made for residents with specific medical needs — these should be requested by Friday 11th at the latest.",
             "We apologise for any inconvenience this may cause and appreciate your patience while these necessary repairs are being completed. It is anticipated that the work will significantly improve water pressure throughout the building once finished.", head='A Formal Communiqué')
sheet(P + '04-reading-formal-communique', *MOD, 'Reading', 'A Formal Communiqué', 4,
      'Read the notice. Formal texts use the <strong>passive</strong> and <strong>impersonal structures</strong> a lot. Notice the register as well as the facts.', [
    mcq('Choose the correct answer', 'Circle A, B, C or D.', [
        ('What is the notice mainly about?', ['A new resident policy', 'Scheduled maintenance work', 'A rent increase', 'A building sale'], 1), ('What are residents advised to do?', ['Leave the building', 'Store water for certain hours', 'Contact a plumber', 'Move to a hotel'], 1),
        ('By when must special requests be made?', ['Monday 14th', 'Wednesday 16th', 'Friday 11th', 'Any time'], 2), ('What does the notice suggest about the final result of the work?', ['Water pressure will improve', 'The building will close', 'Prices will rise', 'Nothing will change'], 0)], cols=1, stage='Understanding'),
    tf('True, False or Doesn\'t say?', None, [
        ('The work will last three days.', True, None), ('Water will be cut off for 24 hours a day.', False, 'only between 9 am and 1 pm'), ('Residents with medical needs can ask for alternative arrangements.', True, None),
        ('The residents will pay for the repairs.', False, "doesn't say"), ('The management apologises for the inconvenience.', True, None)]),
    rewrite('Find the passive structures', 'Find and copy 3 different passive structures from the text (they do not have to be the same tense).', [
        ('1', 'e.g. will be carried out'), ('2', 'e.g. may be temporarily disrupted / has been informed'), ('3', 'e.g. are being completed / can be made / should be requested')], arrow=' → ', stage='Using the language'),
    rewrite('Make it informal', 'Rewrite each formal sentence in simple, informal English.', [
        ('Residents are advised that essential maintenance work will be carried out.', 'We are going to fix some things in the building.'), ('It is recommended that residents store sufficient water.', 'You should keep some water.'),
        ('Alternative arrangements can be made for residents with specific medical needs.', 'If you have medical needs, we can find another solution.'), ('We apologise for any inconvenience.', "Sorry if this causes problems.")], arrow=' →<br>'),
    match('Register', 'Draw a line from each formal word to its informal equivalent.', [
        ('inconvenience', 'problem / trouble'), ('sufficient', 'enough'), ('anticipate', 'expect'), ('disrupt', 'stop / interrupt'), ('queries', 'questions'), ('appreciate', 'be thankful for')]),
    fill('Passive in context', 'Complete with the correct passive form.', [
        'The work [will be carried out] (carry out) on Monday.', 'Residents [have been informed] (inform) of the schedule.', 'Water [may be disrupted] (may / disrupt) for a few hours.', 'The repairs [are being completed] (complete) at the moment.'], long=True),
    rewrite('Register', 'Is this text formal or informal? What tells you that? Give three reasons.', [
        ('Reasons:', 'It is formal: passive structures, formal vocabulary (inconvenience, sufficient), impersonal tone, no contractions.')], arrow=' ', stage='Challenge'),
    write('Write a notice', 'Write a short formal notice (5–6 sentences) to the residents of a building about a change (e.g. new rubbish collection times). Use the passive and formal language.', 6, '', 0),
], pre=RT)

# ------------------------------------------------------------------ 4.5
TASK = '<div class="reading-text"><p><strong>Task.</strong> You have been asked by your local council to write a report on the facilities in your neighbourhood. Your report should:</p><p>• briefly describe the current facilities<br>• identify problems or gaps<br>• make recommendations for improvement</p><p>Write about 140–190 words.</p></div>'
sheet(P + '05-writing-formal-report', *MOD, 'Writing', 'A Formal Report (FCE)', 5,
      'Today you write an FCE-style report. A report has <strong>headings</strong>, a <strong>formal, impersonal style</strong> and clear <strong>recommendations</strong>.', [
    match('Report structure', 'Draw a line from each heading to what it should contain.', [
        ('Introduction', 'The purpose of the report.'), ('Current Situation', 'A description of what exists now.'), ('Problems', 'What is not working well.'), ('Recommendations', 'What should be done to improve things.')], stage='Warm-up'),
    rewrite('Formal language', 'Rewrite each informal phrase in more formal language.', [
        ("There's not enough parking.", 'There is insufficient parking available.'), ('I think they should build a new park.', 'It is recommended that a new park be built.'), ("It's really noisy at night.", 'Noise levels at night are a cause for concern.'), ('Lots of people complain.', 'Many residents have complained.'),
        ('We need more buses.', 'An improvement in public transport is needed.')], arrow=' →<br>'),
    circle('Formal or informal?', 'Choose the more formal option.', [
        '{It is suggested that*|I reckon} the council builds a library.', '{There is a lack of*|There\'s not much} green space.', '{It would be advisable to*|You should} extend the opening hours.', '{Residents have expressed concern*|People are angry} about the noise.', '{The purpose of this report is to*|I want to} describe the facilities.'], cols=1, stage='Practice'),
    fill('Report phrases', 'Complete with <i>purpose, recommend, appears, lack, would</i> or <i>should</i>.', [
        'The [purpose] of this report is to describe the facilities.', 'It [appears] that public transport is limited.', 'There is a [lack] of green spaces.', 'I would [recommend] building a sports centre.', 'This [would] improve the quality of life.', 'The council [should] consider extending opening hours.'], long=True),
    rewrite('Plan your report', 'Make notes (words, not sentences).', [
        ('Introduction (purpose):', ''), ('Current facilities:', ''), ('Problems or gaps:', ''), ('Recommendations (2):', '')], arrow=' ', stage='Challenge'),
    rewrite('Passive and impersonal', 'Rewrite each sentence using the passive or an impersonal structure.', [
        ('People use the library a lot.', 'The library is used a lot.'), ('They closed the swimming pool last year.', 'The swimming pool was closed last year.'), ('I think the council should invest more.', 'It is thought that the council should invest more.'), ('Someone will build a new park next year.', 'A new park will be built next year.')], arrow=' →<br>'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Correct it.', [
        ('Dear sir, I write this report for to inform.', 'The purpose of this report is to inform.'), ('The report is divided in three parts.', 'The report is divided into three parts.'), ('There are not enough of parking.', 'There is not enough parking.'), ('It exists a problem with traffic.', 'There is a traffic problem.'),
        ('In conclusion I recommend to build a park.', 'In conclusion, I recommend building a park.')]),
    write('Write your report', 'Write your report for the task above (140–190 words). Use headings, formal / impersonal language and the passive voice where appropriate.', 14, '', 0),
], pre=TASK)

# ------------------------------------------------------------------ 4.6
sheet(P + '06-review-module-4', *MOD, 'General Review', 'Module 4 Review — Advanced Passive &amp; Causative', 6,
      'This is the review of Module 4. It uses only lessons 4.1–4.5: passive in all tenses, impersonal passive, causative, news and services vocabulary, and formal reports.', [
    fill('Grammar cloze', 'Complete with the passive (any tense), the impersonal passive or the causative.', [
        'This report [was written] (write) by the finance team last week.', 'It [is still being reviewed] (still / review) by the board right now.', 'It [is said] that the merger will be announced soon.', 'We\'re going to [have] the offices [renovated] (renovate) next month.', 'By the end of the year, the new policy [will have been implemented] (already / implement).'], long=True, stage='Grammar'),
    circle('Choose the correct form', None, [
        'The bridge {is building|is being built*}.', 'She {had her hair cut*|had cut her hair}.', 'He {is said to be*|is said that} a spy.', 'The work {will have been finished*|will have finished} by Friday.', 'The decision {has been made*|has made} by the board.']),
    match('Vocabulary: news and services', 'Draw a line from each word to its meaning.', [
        ('merger', 'Two companies becoming one.'), ('outsource', 'To pay another company to do a task.'), ('spokesperson', 'Someone who speaks officially for a company.'), ('maintenance', 'Regular servicing to keep something working.'), ('press release', 'An official statement for journalists.'), ('subscription', 'A regular payment for a service.')], stage='Vocabulary'),
    mcq('Mini-reading', 'Read the text. Circle A, B or C.', [
        ('What is expected to happen by the end of the year?', ['A merger', 'A closure', 'A price increase'], 0), ('What will happen to some services?', ['They will be cancelled', 'They will be outsourced', 'They will be expanded'], 1), ('What will happen to most staff positions?', ['They will be maintained', 'They will disappear', 'They will be outsourced'], 0)], cols=1, stage='Reading',
        pre=reading("It is understood that the two companies will merge by the end of the year. A spokesperson has confirmed that most staff positions will be maintained, though some services will be outsourced to reduce costs.", head='Company update')),
    rewrite('Key-word transformation', KWR, [
        ('People say the company is losing money. (SAID)', 'The company is said to be losing money.'), ('Someone is servicing my car. (HAVING)', 'I am having my car serviced.'), ('They will have built the road by 2030. (BEEN)', 'The road will have been built by 2030.')], arrow=' →<br>'),
    rewrite("Spanish speakers' traps", 'Each sentence has one mistake. Correct it.', [
        ('The house is building now.', 'The house is being built now.'), ('It was made from Picasso.', 'It was made by Picasso.'), ('She had her hair to cut yesterday.', 'She had her hair cut yesterday.'), ('It says that the company will merge.', 'It is said that the company will merge.')]),
    write('A change', 'Write 3–4 formal sentences describing a change at your workplace or in your city, using the passive voice.', 5, '', 0),
])
