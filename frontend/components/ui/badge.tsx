import * as React from 'react'
import { cn } from '@/utils/helpers'

export interface BadgeProps extends React.HTMLAttributes<HTMLDivElement> {
  variant?: 'default' | 'secondary' | 'outline'
}

function Badge({ className, variant = 'default', ...props }: BadgeProps) {
  return (
    <div
      className={cn(
        'inline-flex items-center rounded-full px-2.5 py-1 text-xs font-medium',
        variant === 'default' && 'bg-primary-100 text-primary-700',
        variant === 'secondary' && 'bg-neutral-100 text-neutral-700',
        variant === 'outline' && 'border border-neutral-300 text-neutral-700',
        className
      )}
      {...props}
    />
  )
}

export { Badge }
