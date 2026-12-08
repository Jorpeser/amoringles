export type LessonType = 'grammar' | 'vocabulary' | 'reading' | 'writing' | 'review'

export interface Level {
  id: number
  code: string
  name: string
  sort_order: number
}

export interface ModuleRow {
  id: number
  level_id: number
  position: number
  title: string
  description: string | null
}

export interface Lesson {
  id: number
  module_id: number
  position: number
  type: LessonType
  title: string
  content_md: string | null
  pdf_path: string | null
}

export interface ModuleProgressRow {
  module_id: number
  level_id: number
  position: number
  total_lessons: number
  completed_lessons: number
}

export interface Profile {
  id: string
  display_name: string | null
  start_level_id: number
  onboarded: boolean
}

export interface ModuleView {
  module: ModuleRow
  level: Level
  total: number
  completed: number
  percent: number
  unlocked: boolean
  hasContent: boolean
}

export type CardCategory = 'vocabulary' | 'verbs' | 'grammar'

export interface Card {
  id: string
  lesson_id: number
  category: CardCategory
  front: string
  back: string
  example_en: string
  example_es: string
  hint: string | null
}

export interface CardState {
  card_id: string
  box: number | null
  dismissed: boolean
}
