// Program card component
'use client'

import { motion } from 'framer-motion'
import Link from 'next/link'
import { Star, Users, Clock } from 'lucide-react'

interface ProgramCardProps {
  id: string
  name: string
  description: string
  difficulty_level: string
  category: string
  duration_days: number
  total_sessions: number
  image_url?: string
  price?: number
}

export const ProgramCard = ({
  id,
  name,
  description,
  difficulty_level,
  category,
  duration_days,
  total_sessions,
  price = 0,
}: ProgramCardProps) => {
  const difficultyColors = {
    beginner: 'bg-green-100 text-green-800',
    intermediate: 'bg-blue-100 text-blue-800',
    advanced: 'bg-purple-100 text-purple-800',
  }

  return (
    <motion.div
      whileHover={{ y: -8 }}
      className="card overflow-hidden"
    >
      {/* Image placeholder */}
      <div className="w-full h-48 bg-gradient-to-br from-primary-100 to-secondary-100 rounded-lg mb-4 flex items-center justify-center">
        <span className="text-primary-600 font-semibold">{category}</span>
      </div>

      {/* Content */}
      <div className="space-y-3">
        <div className="flex items-start justify-between">
          <h3 className="heading-3 text-xl">{name}</h3>
          <span
            className={`px-3 py-1 rounded-full text-xs font-semibold ${
              difficultyColors[difficulty_level as keyof typeof difficultyColors] ||
              'bg-gray-100 text-gray-800'
            }`}
          >
            {difficulty_level}
          </span>
        </div>

        <p className="text-neutral-600 text-sm line-clamp-2">{description}</p>

        {/* Stats */}
        <div className="flex items-center gap-4 pt-2 border-t">
          <div className="flex items-center gap-2 text-neutral-600">
            <Clock size={16} />
            <span className="text-sm">{duration_days} days</span>
          </div>
          <div className="flex items-center gap-2 text-neutral-600">
            <Users size={16} />
            <span className="text-sm">{total_sessions} sessions</span>
          </div>
        </div>

        {/* Footer */}
        <div className="flex items-center justify-between pt-4 border-t">
          <span className="text-primary-600 font-semibold">
            {price > 0 ? `$${price}` : 'Free'}
          </span>
          <Link href={`/programs/${id}`} className="btn-secondary text-sm">
            View Details
          </Link>
        </div>
      </div>
    </motion.div>
  )
}
