import { supabase } from './supabase'

export async function setLessonComplete(userId: string, lessonId: number, complete: boolean) {
  if (complete) {
    const { error } = await supabase.from('lesson_progress').upsert({ user_id: userId, lesson_id: lessonId })
    if (error) throw error
  } else {
    const { error } = await supabase
      .from('lesson_progress')
      .delete()
      .eq('user_id', userId)
      .eq('lesson_id', lessonId)
    if (error) throw error
  }
}
