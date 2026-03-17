'use client'

import { ReactNode } from 'react'
import { motion } from 'framer-motion'
import { cn } from '@/utils/helpers'

interface ServiceGridProps {
  children: ReactNode
  className?: string
}

export const ServiceGrid = ({ children, className }: ServiceGridProps) => {
  return (
    <motion.div
      initial={{ opacity: 0, y: 10 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.25 }}
      className={cn('grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3', className)}
    >
      {children}
    </motion.div>
  )
}
