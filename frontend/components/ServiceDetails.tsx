'use client'

import { motion } from 'framer-motion'
import { Sparkles } from 'lucide-react'
import { PrimaryButton } from '@/components/PrimaryButton'
import Image from 'next/image'

interface ServiceDetailsProps {
  title: string
  description: string
  price: number
  image?: string
  onAddToCart: () => void
}

export const ServiceDetails = ({
  title,
  description,
  price,
  image,
  onAddToCart,
}: ServiceDetailsProps) => {
  return (
    <motion.section
      key={title}
      initial={{ opacity: 0, y: 14 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.25 }}
      className="rounded-3xl border border-neutral-200 bg-white p-4 sm:p-5 shadow-sm"
    >
      <div className="h-52 w-full overflow-hidden rounded-2xl bg-gradient-to-br from-primary-100 to-primary-50 flex items-center justify-center">
        {image ? (
          <Image src={image} alt={title} width={600} height={320} className="h-full w-full object-cover" />
        ) : (
          <Sparkles size={42} className="text-primary-700" />
        )}
      </div>

      <div className="mt-4">
        <h2 className="text-xl font-semibold text-neutral-900">{title}</h2>
        <p className="mt-2 text-sm text-neutral-600 leading-6">{description}</p>
        <p className="mt-3 text-2xl font-semibold text-primary-700">${price}</p>
      </div>

      <PrimaryButton className="mt-5" onClick={onAddToCart}>
        Add Program
      </PrimaryButton>
    </motion.section>
  )
}
