import type { Level, ModuleRow, ModuleProgressRow, ModuleView } from './types'

/**
 * Pure derivation of module state from raw rows — no network, no Supabase.
 * Implements BR-2..BR-4 and BR-6 from openspec/spec.md §3.4/§5:
 *   - modules before the user's start level are unlocked for free browsing
 *     and don't count toward the global percentage (BR-4)
 *   - the first module of the itinerary is always unlocked
 *   - every other module unlocks only when the previous itinerary module
 *     is 100% complete (BR-2/BR-3) — a module with 0 lessons (no content
 *     yet) can never reach 100%, so it stays locked, which is the honest
 *     behaviour for not-yet-authored levels.
 */
export function computeModuleViews(
  levels: Level[],
  modules: ModuleRow[],
  progress: ModuleProgressRow[],
  startLevelId: number
): ModuleView[] {
  const levelById = new Map(levels.map((l) => [l.id, l]))
  const progressByModuleId = new Map(progress.map((p) => [p.module_id, p]))
  const startLevel = levelById.get(startLevelId)
  const startSortOrder = startLevel?.sort_order ?? -Infinity

  const ordered = [...modules].sort((a, b) => {
    const la = levelById.get(a.level_id)!
    const lb = levelById.get(b.level_id)!
    return la.sort_order - lb.sort_order || a.position - b.position
  })

  let previousInItineraryComplete = true // the slot before the first itinerary module is trivially "complete"
  return ordered.map((module) => {
    const level = levelById.get(module.level_id)!
    const row = progressByModuleId.get(module.id)
    const total = row?.total_lessons ?? 0
    const completed = row?.completed_lessons ?? 0
    const hasContent = total > 0
    const isBeforeStart = level.sort_order < startSortOrder

    let unlocked: boolean
    if (isBeforeStart) {
      unlocked = true
    } else {
      unlocked = previousInItineraryComplete
      previousInItineraryComplete = hasContent && completed === total
    }

    return {
      module,
      level,
      total,
      completed,
      percent: total > 0 ? Math.round((completed / total) * 100) : 0,
      unlocked,
      hasContent,
    }
  })
}

export function aggregatePercent(views: ModuleView[]): number {
  const total = views.reduce((sum, v) => sum + v.total, 0)
  const completed = views.reduce((sum, v) => sum + v.completed, 0)
  return total > 0 ? Math.round((completed / total) * 100) : 0
}

export function levelPercent(views: ModuleView[], levelId: number): number {
  return aggregatePercent(views.filter((v) => v.level.id === levelId))
}

/** Global % only counts modules from the user's start level onward (BR-4). */
export function globalPercent(views: ModuleView[], startLevelId: number): number {
  const startLevel = views.find((v) => v.level.id === startLevelId)?.level
  const startSortOrder = startLevel?.sort_order ?? -Infinity
  return aggregatePercent(views.filter((v) => v.level.sort_order >= startSortOrder))
}

export function findNextLesson(views: ModuleView[]): ModuleView | undefined {
  return views.find((v) => v.unlocked && v.hasContent && v.completed < v.total)
}
