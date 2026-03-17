'use client'

import { motion } from 'framer-motion'
import { Minus, Plus, Trash2 } from 'lucide-react'

interface CartItemProps {
  id: string
  title: string
  price: number
  quantity: number
  onQuantityChange: (id: string, quantity: number) => void
  onRemove: (id: string) => void
}

export const CartItem = ({
  id,
  title,
  price,
  quantity,
  onQuantityChange,
  onRemove,
}: CartItemProps) => {
  return (
    <motion.div
      layout
      initial={{ opacity: 0, y: 8 }}
      animate={{ opacity: 1, y: 0 }}
      exit={{ opacity: 0, y: 8 }}
      className="rounded-2xl border border-neutral-200 bg-white p-4 shadow-sm"
    >
      <div className="flex items-start justify-between gap-3">
        <div>
          <p className="text-sm text-neutral-500">Yoga Program</p>
          <h4 className="text-base font-semibold text-neutral-900">{title}</h4>
          <p className="mt-1 text-sm text-primary-700 font-medium">${price} per session</p>
        </div>

        <button
          aria-label={`Remove ${title}`}
          onClick={() => onRemove(id)}
          className="rounded-lg p-2 text-neutral-500 hover:bg-red-50 hover:text-red-600"
        >
          <Trash2 size={16} />
        </button>
      </div>

      <div className="mt-4 flex items-center justify-between">
        <div className="inline-flex items-center rounded-xl bg-neutral-100 p-1">
          <button
            aria-label={`Decrease ${title} quantity`}
            onClick={() => onQuantityChange(id, Math.max(1, quantity - 1))}
            className="rounded-lg p-2 text-neutral-700 hover:bg-white"
          >
            <Minus size={16} />
          </button>
          <span className="w-8 text-center text-sm font-semibold text-neutral-900">
            {quantity}
          </span>
          <button
            aria-label={`Increase ${title} quantity`}
            onClick={() => onQuantityChange(id, quantity + 1)}
            className="rounded-lg p-2 text-neutral-700 hover:bg-white"
          >
            <Plus size={16} />
          </button>
        </div>

        <p className="text-base font-semibold text-neutral-900">${(quantity * price).toFixed(2)}</p>
      </div>
    </motion.div>
  )
}
