import type { LessonType } from './types'

export const LESSON_TYPE_LABEL: Record<LessonType, string> = {
  grammar: 'Gramática',
  vocabulary: 'Vocabulario',
  reading: 'Reading',
  writing: 'Writing',
  review: 'Repaso general',
}

/**
 * Two-letter classified-ads tags. Five saturated background colours would be a
 * rainbow under a single-accent system, so type is carried by the letterform and
 * a hairline box — with the accent reserved for `RP`, the only type that marks a
 * milestone. The full Spanish label above stays as the accessible name.
 */
export const LESSON_TYPE_TAG: Record<LessonType, string> = {
  grammar: 'GRAMMAR',
  vocabulary: 'VOCABULARY',
  reading: 'READING',
  writing: 'WRITING',
  review: 'REVIEW',
}

export const LESSON_TYPE_TAG_CLASS: Record<LessonType, string> = {
  grammar: 'type-tag',
  vocabulary: 'type-tag',
  reading: 'type-tag',
  writing: 'type-tag',
  review: 'type-tag type-tag--mark',
}
