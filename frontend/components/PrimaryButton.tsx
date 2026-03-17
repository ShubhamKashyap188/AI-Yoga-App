'use client'

import { motion } from 'framer-motion'
import { ReactNode } from 'react'
import { cn } from '@/utils/helpers'

interface PrimaryButtonProps {
  children: ReactNode
  onClick?: () => void
  type?: 'button' | 'submit'
  disabled?: boolean
  className?: string
}

export const PrimaryButton = ({
  children,
  onClick,
  type = 'button',
  disabled = false,
  className,
}: PrimaryButtonProps) => {
  return (
    <motion.button
      whileTap={{ scale: disabled ? 1 : 0.98 }}
      whileHover={{ scale: disabled ? 1 : 1.01 }}
      onClick={onClick}
      type={type}
      disabled={disabled}
      className={cn(
        'w-full rounded-2xl bg-primary-600 px-4 py-3.5 text-sm font-semibold text-white',
        'shadow-sm transition-colors hover:bg-primary-700 disabled:cursor-not-allowed disabled:bg-neutral-400',
        className
      )}
    >
      {children}
    </motion.button>
  )
}
