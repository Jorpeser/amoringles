// Source of truth for the seed. Mirrors docs/curriculum.md exactly.
// A1/A2 are fully detailed (lesson-level); B1/B2 are module-level only for
// now — `lessons: []` means "content pending", not "empty module".
// ponytail: lessons for B1/B2 are TBD; add them here once curriculum.md
// gets the same lesson-level detail A1/A2 already have.

const g = (title) => ({ type: 'grammar', title })
const v = (title) => ({ type: 'vocabulary', title })
const r = (title) => ({ type: 'reading', title })
const w = (title) => ({ type: 'writing', title })
const review = (title) => ({ type: 'review', title })

export const curriculum = [
  {
    code: 'A1',
    name: 'A1 — Beginner',
    modules: [
      {
        title: 'First Steps',
        description: 'Presentarse y dar información personal básica.',
        lessons: [
          g('Verbo to be (+/-/?) y pronombres sujeto'),
          v('Alfabeto, números 0-100, países y nacionalidades, saludos'),
          r('Nice to meet you'),
          w('Formulario personal y presentación'),
          review('Repaso general — Módulo 1'),
        ],
      },
      {
        title: 'People & Things',
        description: 'Familia; describir personas y objetos.',
        lessons: [
          g('a/an, plurales regulares e irregulares, this/that/these/those'),
          g("Posesivos, genitivo 's, have got"),
          v('Familia, objetos cotidianos, colores, opuestos'),
          r('My family'),
          w('Describir a una persona'),
          review('Repaso general — Módulo 2'),
        ],
      },
      {
        title: 'My World',
        description: 'Casa y entorno; expresar habilidad.',
        lessons: [
          g('There is/are, some/any, preposiciones de lugar'),
          g("Can/can't, imperativos"),
          v('Casa y muebles, lugares de la ciudad, lenguaje de aula'),
          r('An unusual house'),
          w('Describir tu casa o barrio'),
          review('Repaso general — Módulo 3'),
        ],
      },
      {
        title: 'Daily Life',
        description: 'Rutinas y hábitos; decir la hora.',
        lessons: [
          g('Present simple, 3ª persona -s/-es, do/does'),
          g('Adverbios de frecuencia, la hora, at/in/on'),
          v('Rutinas diarias, días y meses, trabajos'),
          r('A day in the life of a nurse'),
          w('My typical day'),
          review('Repaso general — Módulo 4'),
        ],
      },
      {
        title: 'Likes & Food',
        description: 'Gustos, pedir comida, invitar.',
        lessons: [
          g('like/love/hate + -ing, pronombres objeto'),
          g('Contables/incontables, how much/many, would like'),
          v('Comida y bebida, tiempo libre, play/go/do + deporte'),
          r('Menú + Breakfast around the world'),
          w('Nota / invitación breve'),
          review('Repaso general — Módulo 5'),
        ],
      },
      {
        title: 'Now & Then',
        description: 'Acciones en curso y primeros pasos en el pasado.',
        lessons: [
          g('Present continuous; present simple vs continuous'),
          g('Was/were, there was/were'),
          v('Ropa, tiempo atmosférico, estaciones'),
          r('Postal / blog de vacaciones'),
          w('Una postal'),
          review('Repaso general + Checkpoint A1 (estilo Cambridge)'),
        ],
      },
    ],
  },
  {
    code: 'A2',
    name: 'A2 — Elementary',
    modules: [
      {
        title: 'Talking About the Past',
        description: 'Narrar hechos pasados y contar biografías.',
        lessons: [
          g('Past simple regular (spelling/pronunciación -ed) + 25 irregulares'),
          g("Preguntas y negativas con did; ago, last, yesterday, in + año"),
          v('Etapas de la vida (be born, grow up, graduate...), fechas y años'),
          r('Biografía (formato A2 Key Part 3)'),
          w('My last weekend / mini-biografía'),
          review('Repaso general — Módulo 1'),
        ],
      },
      {
        title: 'Describing & Comparing',
        description: 'Comparar lugares, cosas y personas.',
        lessons: [
          g('Comparativos (-er / more, irregulares)'),
          g('Superlativos + (not) as...as'),
          v('Geografía, ciudad vs campo, adjetivos descriptivos'),
          r('Three cities to visit (formato A2 Key Part 2)'),
          w('Comparar dos lugares'),
          review('Repaso general — Módulo 2'),
        ],
      },
      {
        title: 'Plans & Futures',
        description: 'Planes, arreglos y predicciones.',
        lessons: [
          g('Be going to + present continuous con valor de futuro'),
          g("Will/won't (predicción, decisión espontánea, ofrecimiento)"),
          v('Viajes y vacaciones, equipaje, alojamiento'),
          r('Página web de viajes + emails de planes'),
          w('Email haciendo o respondiendo planes (A2 Key Writing Part 6)'),
          review('Repaso general — Módulo 3'),
        ],
      },
      {
        title: 'Rules & Advice',
        description: 'Obligación, prohibición y consejo.',
        lessons: [
          g("Must/mustn't, have to / don't have to"),
          g("Should/shouldn't + imperativos para instrucciones"),
          v('Salud y cuerpo, señales y avisos'),
          r('Señales, avisos y mensajes cortos (formato A2 Key Part 1)'),
          w('Nota dando instrucciones o consejo'),
          review('Repaso general — Módulo 4'),
        ],
      },
      {
        title: 'Experiences',
        description: 'Experiencias vividas y contraste con hechos concretos.',
        lessons: [
          g('Present perfect + ever/never; been vs gone'),
          g('Present perfect vs past simple'),
          v('Transporte, experiencias, tecnología cotidiana'),
          r("Blog: Experiences I'll never forget"),
          w('Email informal contando una experiencia'),
          review('Repaso general — Módulo 5'),
        ],
      },
      {
        title: 'Connecting & Storytelling',
        description: 'Narrar historias con cohesión.',
        lessons: [
          g('Past continuous; contraste con past simple (when/while)'),
          g('Conectores (because, so, but, when, while), secuenciadores, adverbios de modo'),
          v('Sentimientos y emociones, say/tell, verbos de movimiento'),
          r('Relato corto'),
          w('Historia a partir de 3 viñetas (A2 Key Writing Part 7)'),
          review('Repaso general + Checkpoint A2 (estilo KET)'),
        ],
      },
    ],
  },
  {
    code: 'B1',
    name: 'B1 — Intermediate',
    modules: [
      {
        title: 'Consolidating Time',
        description: 'Repaso A2 + present perfect continuous, for/since/just/already/yet, used to.',
        lessons: [
          g('Present perfect simple vs continuous'),
          g("for/since/just/already/yet; used to"),
          v('Hábitos, rutinas y cambios vitales (get used to, give up, take up...)'),
          r('Textos cortos formato PET Part 1-2 (matching persona-texto)'),
          w('Párrafo cohesionado sobre un cambio en tu vida'),
          review('Repaso general — Módulo 1'),
        ],
      },
      {
        title: 'Futures & Real Conditions',
        description: 'Contraste de futuros, first conditional, when/unless/as soon as.',
        lessons: [
          g('Repaso de futuros (will/going to/present continuous) + first conditional'),
          g('when/unless/as soon as/before/after + futuro'),
          v('Medio ambiente y tecnología'),
          r('Artículo sobre medio ambiente/tecnología con predicciones'),
          w('Email informal estilo PET (~100 palabras)'),
          review('Repaso general — Módulo 2'),
        ],
      },
      {
        title: 'Hypothesis & Advice',
        description: 'Second conditional; modales de probabilidad y deducción (might/could/must).',
        lessons: [
          g('Second conditional'),
          g("Modales de deducción y probabilidad (might/could/must/can't)"),
          v('Dilemas y consejo (face a dilemma, weigh up, on balance...)'),
          r('Texto de opinión sobre un dilema cotidiano'),
          w('Artículo breve dando tu opinión'),
          review('Repaso general — Módulo 3'),
        ],
      },
      {
        title: "Other People's Words",
        description: 'Reported speech (afirmaciones, preguntas, órdenes); say vs tell.',
        lessons: [
          g('Reported speech — afirmaciones y preguntas'),
          g("Reported speech — órdenes y peticiones; say vs tell"),
          v('Comunicación y medios (claim, mention, deny, complain...)'),
          r('Entrevista o noticia breve'),
          w('Mensaje/informe resumiendo lo que alguien dijo'),
          review('Repaso general — Módulo 4'),
        ],
      },
      {
        title: 'Passive & Processes',
        description: 'Pasiva en presente y pasado; have something done (introducción).',
        lessons: [
          g('Voz pasiva — presente y pasado'),
          g("have/get something done (introducción)"),
          v('Procesos, inventos y noticias'),
          r('Texto expositivo (cómo se fabrica/inventó algo)'),
          w('Describir un proceso paso a paso'),
          review('Repaso general — Módulo 5'),
        ],
      },
      {
        title: 'Defining the World',
        description: 'Oraciones de relativo especificativas; cuantificadores; too/enough.',
        lessons: [
          g('Oraciones de relativo especificativas (who/which/that/where/whose)'),
          g('Cuantificadores; too/enough'),
          v('Descripciones precisas y definiciones'),
          r('Texto con open cloze (formato PET)'),
          w('Definir y describir un objeto o persona'),
          review('Repaso general — Módulo 6'),
        ],
      },
      {
        title: 'Fluency & Exam Texts',
        description: 'Gerundios e infinitivos; phrasal verbs frecuentes; conectores. Checkpoint B1 estilo PET.',
        lessons: [
          g('Gerundios e infinitivos (verb + -ing vs verb + to)'),
          g('Phrasal verbs frecuentes + conectores de nivel B1 (repaso integral)'),
          v('Repaso léxico integral de B1'),
          r('Texto largo formato PET (Reading Part 3-4)'),
          w('PET Writing Part 2 — artículo o historia'),
          review('Repaso general + Checkpoint B1 (estilo PET)'),
        ],
      },
    ],
  },
  {
    code: 'B2',
    name: 'B2 — Upper Intermediate',
    modules: [
      {
        title: 'Advanced Narrative',
        description: 'Narrative tenses (past perfect simple/continuous), used to/would.',
        lessons: [
          g('Narrative tenses — past perfect simple vs continuous'),
          g('used to vs would para hábitos pasados'),
          v('Narración: tension, twist, flashback, climax...'),
          r('Texto largo formato FCE Reading Part 5'),
          w('Historia (FCE Writing)'),
          review('Repaso general — Módulo 1'),
        ],
      },
      {
        title: 'Degrees of Certainty',
        description: "Future perfect/continuous; especulación presente y pasada (must have / can't have).",
        lessons: [
          g('Future perfect y future continuous'),
          g("Especulación pasada (must/might/could/can't have + participio)"),
          v('Ciencia y sociedad'),
          r('Texto con inferencia (formato FCE)'),
          w('Ensayo especulativo sobre el futuro de la ciencia'),
          review('Repaso general — Módulo 2'),
        ],
      },
      {
        title: 'Full Conditionals',
        description: 'Third conditional, mixed conditionals, wish / if only.',
        lessons: [
          g('Third conditional'),
          g('Mixed conditionals; wish / if only'),
          v('Arrepentimiento e hipótesis (regret, in hindsight, looking back...)'),
          r('Key word transformations (formato FCE Part 4)'),
          w('Ensayo de opinión sobre una decisión del pasado'),
          review('Repaso general — Módulo 3'),
        ],
      },
      {
        title: 'Advanced Passive & Causative',
        description: 'Pasiva en todos los tiempos; pasiva impersonal; have/get something done.',
        lessons: [
          g('Pasiva en todos los tiempos verbales'),
          g('Pasiva impersonal (it is said that...); have/get something done avanzado'),
          v('Noticias y servicios'),
          r('Texto de estilo formal (comunicado, informe)'),
          w('Informe formal (FCE Writing)'),
          review('Repaso general — Módulo 4'),
        ],
      },
      {
        title: 'Advanced Reporting',
        description: 'Reporting verbs con patrones (suggest doing, accuse of...).',
        lessons: [
          g('Reporting verbs con patrón verb + -ing (suggest doing, admit doing...)'),
          g('Reporting verbs con patrón verb + preposition + -ing (accuse of, insist on...)'),
          v('Debate y opinión (claim, refute, concede, stand by...)'),
          r('Artículo de debate/opinión'),
          w('Ensayo discursivo (dos posturas)'),
          review('Repaso general — Módulo 5'),
        ],
      },
      {
        title: 'Lexical Precision',
        description: 'Word formation, colocaciones, phrasal verbs B2, conectores avanzados (FCE Use of English 1-4).',
        lessons: [
          g('Word formation (prefijos y sufijos)'),
          g('Colocaciones y phrasal verbs de nivel B2'),
          v('Batería FCE Use of English Parts 1-2'),
          r('Texto con vocabulario de precisión'),
          w('Reseña (review) de un libro, película o restaurante'),
          review('Repaso general — Módulo 6'),
        ],
      },
      {
        title: 'Exam Writing Mastery',
        description: 'Relativas explicativas; inversión (introducción); repaso integral. Checkpoint B2 estilo FCE.',
        lessons: [
          g('Oraciones de relativo explicativas (non-defining)'),
          g('Inversión para dar énfasis (Never have I..., Not only did...)'),
          v('Repaso léxico integral de B2'),
          r('Texto largo formato FCE (Reading Part 5-6)'),
          w('Elección guiada: essay, report, review o carta formal (FCE Writing)'),
          review('Repaso general + Checkpoint B2 (estilo FCE)'),
        ],
      },
    ],
  },
]
