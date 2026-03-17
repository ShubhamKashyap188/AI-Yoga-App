// Modern section header
'use client'

import { motion } from 'framer-motion'
import { ReactNode } from 'react'

interface SectionHeaderProps {
  title: string
  subtitle?: string
  action?: ReactNode
  className?: string
}

export const SectionHeader = ({
  title,
  subtitle,
  action,
  className,
}: SectionHeaderProps) => {
  return (
    <motion.div
      initial={{ opacity: 0, y: -10 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.3 }}
      className={`flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 mb-8 ${
        className || ''
      }`}
    >
      <div>
        <h2 className="text-3xl sm:text-4xl font-bold text-neutral-900">
          {title}
        </h2>
        {subtitle && (
          <p className="text-neutral-600 mt-2 text-base sm:text-lg">
            {subtitle}
          </p>
        )}
      </div>
      {action && <div>{action}</div>}
    </motion.div>
  )
}
