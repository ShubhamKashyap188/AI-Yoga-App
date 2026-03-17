// Pose card component
'use client'

import { motion } from 'framer-motion'
import Link from 'next/link'
import { Badge } from './Badge'

interface PoseCardProps {
  id: string
  name: string
  sanskrit_name?: string
  description: string
  difficulty_level: string
  benefits: string[]
  duration_seconds: number
}

export const PoseCard = ({
  id,
  name,
  sanskrit_name,
  description,
  difficulty_level,
  benefits,
  duration_seconds,
}: PoseCardProps) => {
  return (
    <motion.div
      whileHover={{ scale: 1.02 }}
      className="card h-full"
    >
      {/* Pose visualization placeholder */}
      <div className="w-full h-40 bg-gradient-to-br from-primary-100 to-secondary-100 rounded-lg mb-4 flex items-center justify-center">
        <div className="text-center">
          <div className="text-4xl mb-2">🧘</div>
          <span className="text-primary-600 font-semibold text-sm">Pose</span>
        </div>
      </div>

      {/* Content */}
      <div className="space-y-3">
        <div>
          <h3 className="font-semibold text-lg">{name}</h3>
          {sanskrit_name && <p className="text-sm text-neutral-600 italic">{sanskrit_name}</p>}
        </div>

        <p className="text-neutral-600 text-sm line-clamp-2">{description}</p>

        {/* Benefits */}
        <div className="space-y-2">
          <p className="text-xs font-semibold text-neutral-700">Benefits:</p>
          <div className="flex flex-wrap gap-2">
            {(benefits || []).slice(0, 3).map((benefit, index) => (
              <Badge key={index} variant="secondary">
                {benefit}
              </Badge>
            ))}
            {(benefits || []).length === 0 && (
              <Badge variant="secondary">General wellness</Badge>
            )}
          </div>
        </div>

        {/* Footer */}
        <div className="flex items-center justify-between pt-4 border-t">
          <span className="text-xs px-2 py-1 rounded-full bg-primary-50 text-primary-700 capitalize">
            {difficulty_level}
          </span>
          <span className="text-sm text-neutral-600">{Math.ceil(duration_seconds / 60)} min</span>
          <Link href={`/poses/${id}`} className="text-primary-600 hover:text-primary-700 font-semibold">
            Learn More →
          </Link>
        </div>
      </div>
    </motion.div>
  )
}
