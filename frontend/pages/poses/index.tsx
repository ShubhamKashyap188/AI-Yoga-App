// Poses page
'use client'

import { useState, useEffect } from 'react'
import { PoseCard } from '@/components/PoseCard'
import { yogaService } from '@/services/api-services'
import { HeroSection } from '@/components/HeroSection'

interface YogaPose {
  _id?: string
  id?: string
  name: string
  sanskrit_name?: string
  description?: string
  difficulty_level?: string
  benefits?: string[]
  duration_seconds?: number
}

export default function PosesPage() {
  const [poses, setPoses] = useState<YogaPose[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)
  const [searchQuery, setSearchQuery] = useState('')
  const [selectedDifficulty, setSelectedDifficulty] = useState<string | null>(null)

  useEffect(() => {
    const fetchPoses = async () => {
      setLoading(true)
      setError(null)
      try {
        const query = searchQuery.trim()
        if (query.length >= 2) {
          const response = await yogaService.searchPoses(searchQuery)
          setPoses(response.data.results || [])
        } else {
          const response = await yogaService.getPoses(selectedDifficulty)
          setPoses(response.data)
        }
      } catch (error) {
        console.error('Error fetching poses:', error)
        setError('Unable to load poses right now. Please try again.')
        setPoses([])
      } finally {
        setLoading(false)
      }
    }

    const timer = setTimeout(() => {
      fetchPoses()
    }, 300)

    return () => clearTimeout(timer)
  }, [searchQuery, selectedDifficulty])

  return (
    <div>
      <HeroSection
        title="Yoga Pose Library"
        subtitle="Explore our comprehensive collection of yoga poses with detailed instructions"
        backgroundGradient
      />

      <section className="py-12 px-4 sm:px-6 lg:px-8">
        <div className="max-w-6xl mx-auto">
          {/* Search and Filter */}
          <div className="mb-12 space-y-4">
            <input
              type="text"
              placeholder="Search poses..."
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              className="w-full px-4 py-3 border rounded-lg focus:outline-none focus:ring-2 focus:ring-primary-500"
            />

            <div className="flex gap-2 flex-wrap">
              {['All', 'beginner', 'intermediate', 'advanced'].map((level) => (
                <button
                  key={level}
                  onClick={() => setSelectedDifficulty(level === 'All' ? null : level)}
                  className={`px-4 py-2 rounded-lg font-semibold transition-colors ${
                    (level === 'All' && selectedDifficulty === null) ||
                    selectedDifficulty === level
                      ? 'bg-primary-600 text-white'
                      : 'bg-neutral-100 text-neutral-900 hover:bg-neutral-200'
                  }`}
                >
                  {level.charAt(0).toUpperCase() + level.slice(1)}
                </button>
              ))}
            </div>
          </div>

          {/* Poses Grid */}
          {loading ? (
            <div className="text-center py-12">
              <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600 mx-auto" />
            </div>
          ) : error ? (
            <div className="text-center py-12">
              <p className="text-red-600">{error}</p>
            </div>
          ) : poses.length === 0 ? (
            <div className="text-center py-12">
              <p className="text-neutral-600">No poses found. Try a different search.</p>
            </div>
          ) : (
            <div className="grid md:grid-cols-3 gap-8">
              {poses.map((pose) => (
                <PoseCard
                  key={pose._id || pose.id || pose.name}
                  id={pose._id || pose.id || ''}
                  name={pose.name}
                  sanskrit_name={pose.sanskrit_name}
                  description={pose.description || 'Guided yoga pose practice.'}
                  difficulty_level={pose.difficulty_level || 'beginner'}
                  benefits={pose.benefits || []}
                  duration_seconds={pose.duration_seconds || 60}
                />
              ))}
            </div>
          )}
        </div>
      </section>
    </div>
  )
}
