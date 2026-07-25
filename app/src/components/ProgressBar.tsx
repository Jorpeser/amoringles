/**
 * A rule that fills, not a pill that grows. Animates `transform` (never width),
 * so the fill is GPU-composited and the layout never reflows.
 */
export function ProgressBar({
  percent,
  label,
  className = '',
}: {
  percent: number
  label: string
  className?: string
}) {
  const value = Math.min(100, Math.max(0, Math.round(percent)))

  return (
    <div
      role="progressbar"
      aria-valuenow={value}
      aria-valuemin={0}
      aria-valuemax={100}
      aria-label={label}
      className={`progress ${className}`}
    >
      <div className="progress__fill" style={{ transform: `scaleX(${value / 100})` }} />
    </div>
  )
}
