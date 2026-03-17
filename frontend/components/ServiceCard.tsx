'use client'

import { motion } from 'framer-motion'
import { Plus } from 'lucide-react'
import { ReactNode } from 'react'
import { cn } from '@/utils/helpers'
import Image from 'next/image'

interface ServiceCardProps {
  id: string
  title: string
  description: string
  price?: number
  icon?: ReactNode
  image?: string
  selected?: boolean
  onSelect?: (id: string) => void
  onAdd?: (id: string) => void
}

export const ServiceCard = ({
  id,
  title,
  description,
  price,
  icon,
  image,
  selected = false,
  onSelect,
  onAdd,
}: ServiceCardProps) => {
  return (
    <motion.article
      layout
      whileHover={{ y: -4 }}
      whileTap={{ scale: 0.99 }}
      onClick={() => onSelect?.(id)}
      className={cn(
        'group rounded-3xl border p-4 bg-white shadow-sm cursor-pointer',
        'min-h-[230px] flex flex-col gap-3 transition-all duration-200',
        selected
          ? 'border-primary-500 ring-2 ring-primary-100 shadow-md'
          : 'border-neutral-200 hover:border-primary-300 hover:shadow-md'
      )}
    >
      <div className="h-28 w-full rounded-2xl overflow-hidden bg-primary-50 flex items-center justify-center text-primary-700">
        {image ? (
          <Image src={image} alt={title} width={400} height={160} className="h-full w-full object-cover" />
        ) : (
          <span className="text-4xl">{icon}</span>
        )}
      </div>

      <div className="flex-1">
        <h3 className="text-base font-semibold text-neutral-900">{title}</h3>
        <p className="mt-1 text-sm text-neutral-600 line-clamp-2">{description}</p>
      </div>

      <div className="flex items-center justify-between gap-2">
        {typeof price === 'number' ? (
          <p className="text-lg font-semibold text-neutral-900">${price}</p>
        ) : (
          <div />
        )}
        {onAdd && (
          <motion.button
            whileTap={{ scale: 0.95 }}
            onClick={(event) => {
              event.stopPropagation()
              onAdd?.(id)
            }}
            className="inline-flex items-center gap-1 rounded-xl bg-primary-600 px-3 py-2 text-sm font-semibold text-white"
          >
            <Plus size={16} />
            Add
          </motion.button>
        )}
      </div>
    </motion.article>
  )
}
