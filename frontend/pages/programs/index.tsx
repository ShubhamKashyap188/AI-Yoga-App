// Programs page
'use client'

import { useState, useEffect } from 'react'
import { ProgramCard } from '@/components/ProgramCard'
import { yogaService } from '@/services/api-services'
import { HeroSection } from '@/components/HeroSection'

export default function ProgramsPage() {
  const [programs, setPrograms] = useState([])
  const [loading, setLoading] = useState(true)
  const [selectedCategory, setSelectedCategory] = useState<string | null>(null)

  useEffect(() => {
    const fetchPrograms = async () => {
      try {
        const response = await yogaService.getPrograms(selectedCategory, 20)
        setPrograms(response.data)
      } catch (error) {
        console.error('Error fetching programs:', error)
      } finally {
        setLoading(false)
      }
    }

    fetchPrograms()
  }, [selectedCategory])

  const categories = ['Flexibility', 'Strength', 'Wellness', 'Meditation']

  return (
    <div>
      <HeroSection
        title="Yoga Programs"
        subtitle="Choose from our curated collection of yoga programs"
        backgroundGradient
      />

      <section className="py-12 px-4 sm:px-6 lg:px-8">
        <div className="max-w-6xl mx-auto">
          {/* Category Filter */}
          <div className="flex gap-4 mb-12 flex-wrap">
            <button
              onClick={() => setSelectedCategory(null)}
              className={`px-4 py-2 rounded-lg font-semibold transition-colors ${
                selectedCategory === null
                  ? 'bg-primary-600 text-white'
                  : 'bg-neutral-100 text-neutral-900 hover:bg-neutral-200'
              }`}
            >
              All Programs
            </button>
            {categories.map((cat) => (
              <button
                key={cat}
                onClick={() => setSelectedCategory(cat)}
                className={`px-4 py-2 rounded-lg font-semibold transition-colors ${
                  selectedCategory === cat
                    ? 'bg-primary-600 text-white'
                    : 'bg-neutral-100 text-neutral-900 hover:bg-neutral-200'
                }`}
              >
                {cat}
              </button>
            ))}
          </div>

          {/* Programs Grid */}
          {loading ? (
            <div className="text-center py-12">
              <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600 mx-auto" />
            </div>
          ) : (
            <div className="grid md:grid-cols-3 gap-8">
              {programs.map((program: any) => (
                <ProgramCard key={program._id} {...program} id={program._id} />
              ))}
            </div>
          )}
        </div>
      </section>
    </div>
  )
}
