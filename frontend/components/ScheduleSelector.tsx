'use client'

import { motion } from 'framer-motion'
import type { ReactNode } from 'react'
import { Calendar, Clock3, Repeat } from 'lucide-react'

export type ScheduleType = 'instant' | 'scheduled' | 'recurring'

interface ScheduleSelectorProps {
  selectedType: ScheduleType
  onChange: (value: ScheduleType) => void
}

const options: { id: ScheduleType; label: string; icon: ReactNode }[] = [
  { id: 'instant', label: 'Instant', icon: <Clock3 size={18} /> },
  { id: 'scheduled', label: 'Scheduled', icon: <Calendar size={18} /> },
  { id: 'recurring', label: 'Recurring', icon: <Repeat size={18} /> },
]

export const ScheduleSelector = ({ selectedType, onChange }: ScheduleSelectorProps) => {
  return (
    <div className="rounded-2xl border border-neutral-200 bg-white p-4 shadow-sm">
      <h3 className="text-base font-semibold text-neutral-900">Session Schedule</h3>
      <div className="mt-3 grid grid-cols-3 gap-2">
        {options.map((option) => (
          <motion.button
            key={option.id}
            whileTap={{ scale: 0.98 }}
            onClick={() => onChange(option.id)}
            className={
              selectedType === option.id
                ? 'rounded-xl border border-primary-400 bg-primary-50 px-2 py-3 text-primary-800'
                : 'rounded-xl border border-neutral-200 bg-neutral-50 px-2 py-3 text-neutral-700'
            }
          >
            <div className="mx-auto mb-1 flex w-fit">{option.icon}</div>
            <span className="text-xs font-medium">{option.label}</span>
          </motion.button>
        ))}
      </div>
    </div>
  )
}
