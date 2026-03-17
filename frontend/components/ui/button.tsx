import * as React from 'react'
import { cn } from '@/utils/helpers'

export interface ButtonProps extends React.ButtonHTMLAttributes<HTMLButtonElement> {
  variant?: 'default' | 'outline' | 'ghost' | 'secondary'
  size?: 'default' | 'sm' | 'lg'
}

const Button = React.forwardRef<HTMLButtonElement, ButtonProps>(
  ({ className, variant = 'default', size = 'default', ...props }, ref) => {
    return (
      <button
        className={cn(
          'inline-flex items-center justify-center rounded-xl text-sm font-medium transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-primary-500 disabled:pointer-events-none disabled:opacity-50',
          variant === 'default' && 'bg-primary-600 text-white hover:bg-primary-700',
          variant === 'secondary' && 'bg-neutral-100 text-neutral-900 hover:bg-neutral-200',
          variant === 'outline' && 'border border-neutral-300 bg-white text-neutral-900 hover:bg-neutral-50',
          variant === 'ghost' && 'text-neutral-700 hover:bg-neutral-100',
          size === 'default' && 'h-10 px-4 py-2',
          size === 'sm' && 'h-8 rounded-lg px-3',
          size === 'lg' && 'h-11 rounded-xl px-6',
          className
        )}
        ref={ref}
        {...props}
      />
    )
  }
)
Button.displayName = 'Button'

export { Button }
