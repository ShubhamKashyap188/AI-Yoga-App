'use client'

import { useEffect, useState } from 'react'
import { useRouter } from 'next/router'
import Link from 'next/link'
import { yogaService } from '@/services/api-services'
import { HeroSection } from '@/components/HeroSection'

interface YogaPoseDetail {
  _id?: string
  id?: string
  name: string
  sanskrit_name?: string
  description?: string
  difficulty_level?: string
  benefits?: string[]
  precautions?: string[]
  duration_seconds?: number
  instructions?: { step: number; description: string }[]
}

export default function PoseDetailsPage() {
  const router = useRouter()
  const { id } = router.query

  const [pose, setPose] = useState<YogaPoseDetail | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    const poseId = typeof id === 'string' ? id : ''
    if (!poseId) {
      return
    }

    const fetchPose = async () => {
      setLoading(true)
      setError(null)
      try {
        const response = await yogaService.getPose(poseId)
        setPose(response.data)
      } catch (err) {
        console.error('Error fetching pose details:', err)
        setError('Unable to load pose details.')
      } finally {
        setLoading(false)
      }
    }

    fetchPose()
  }, [id])

  return (
    <div>
      <HeroSection
        title={pose?.name || 'Yoga Pose'}
        subtitle={pose?.sanskrit_name || 'Pose details and guided instructions'}
        backgroundGradient
      />

      <section className="py-12 px-4 sm:px-6 lg:px-8">
        <div className="max-w-4xl mx-auto">
          {loading ? (
            <div className="text-center py-12">
              <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600 mx-auto" />
            </div>
          ) : error || !pose ? (
            <div className="text-center py-12 space-y-4">
              <p className="text-red-600">{error || 'Pose not found.'}</p>
              <Link href="/poses" className="btn-outline">
                Back to Pose Library
              </Link>
            </div>
          ) : (
            <div className="card space-y-6">
              <div>
                <h2 className="heading-3 text-primary-900">{pose.name}</h2>
                {pose.sanskrit_name && (
                  <p className="text-neutral-600 italic mt-1">{pose.sanskrit_name}</p>
                )}
                <p className="text-sm mt-3 inline-block px-3 py-1 rounded-full bg-primary-50 text-primary-700 capitalize">
                  {pose.difficulty_level || 'beginner'}
                </p>
              </div>

              <p className="text-neutral-700 leading-7">{pose.description || 'No description available.'}</p>

              <div>
                <h3 className="font-semibold text-lg mb-2">Benefits</h3>
                <ul className="list-disc list-inside text-neutral-700 space-y-1">
                  {(pose.benefits || ['General wellness']).map((benefit, index) => (
                    <li key={index}>{benefit}</li>
                  ))}
                </ul>
              </div>

              <div>
                <h3 className="font-semibold text-lg mb-2">Precautions</h3>
                <ul className="list-disc list-inside text-neutral-700 space-y-1">
                  {(pose.precautions || ['Consult a yoga instructor before practice.']).map((item, index) => (
                    <li key={index}>{item}</li>
                  ))}
                </ul>
              </div>

              <div>
                <h3 className="font-semibold text-lg mb-2">Instructions</h3>
                <ol className="list-decimal list-inside text-neutral-700 space-y-2">
                  {(pose.instructions || []).map((instruction) => (
                    <li key={instruction.step}>{instruction.description}</li>
                  ))}
                  {(pose.instructions || []).length === 0 && (
                    <li>Follow a guided breathing and alignment practice.</li>
                  )}
                </ol>
              </div>

              <Link href="/poses" className="btn-outline inline-block">
                Back to Pose Library
              </Link>
            </div>
          )}
        </div>
      </section>
    </div>
  )
}
