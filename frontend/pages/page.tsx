// Home page
'use client'

import { HeroSection } from '@/components/HeroSection'
import { ProgramCard } from '@/components/ProgramCard'
import { PoseCard } from '@/components/PoseCard'
import { motion } from 'framer-motion'
import { useEffect, useState } from 'react'
import { yogaService } from '@/services/api-services'

export default function Home() {
  const [programs, setPrograms] = useState([])
  const [poses, setPoses] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const fetchData = async () => {
      try {
        const [programsRes, posesRes] = await Promise.all([
          yogaService.getPrograms(),
          yogaService.getPoses(),
        ])
        setPrograms(programsRes.data.slice(0, 3))
        setPoses(posesRes.data.slice(0, 6))
      } catch (error) {
        console.error('Error fetching data:', error)
      } finally {
        setLoading(false)
      }
    }

    fetchData()
  }, [])

  return (
    <div>
      {/* Hero Section */}
      <HeroSection
        title="Start Your Yoga Journey"
        subtitle="Personalized yoga programs with AI coaching, tailored to your goals and experience level"
        ctaText="Create Your Plan"
      />

      {/* Benefits Section */}
      <section className="py-16 px-4 sm:px-6 lg:px-8 bg-neutral-50">
        <div className="max-w-6xl mx-auto">
          <h2 className="heading-2 text-center mb-12">Why Choose Yoga Flow?</h2>

          <div className="grid md:grid-cols-3 gap-8">
            {[
              { icon: '🎯', title: 'AI-Personalized', desc: 'Plans tailored to your goals' },
              { icon: '📱', title: 'Mobile-First', desc: 'Practice anywhere, anytime' },
              { icon: '👨‍🏫', title: 'Expert Guidance', desc: 'Learn from certified instructors' },
            ].map((benefit, index) => (
              <motion.div
                key={index}
                whileHover={{ y: -5 }}
                className="card text-center"
              >
                <div className="text-5xl mb-4">{benefit.icon}</div>
                <h3 className="font-semibold text-lg mb-2">{benefit.title}</h3>
                <p className="text-neutral-600">{benefit.desc}</p>
              </motion.div>
            ))}
          </div>
        </div>
      </section>

      {/* Featured Programs */}
      {!loading && programs.length > 0 && (
        <section className="py-16 px-4 sm:px-6 lg:px-8">
          <div className="max-w-6xl mx-auto">
            <h2 className="heading-2 text-center mb-12">Featured Programs</h2>
            <div className="grid md:grid-cols-3 gap-8">
              {programs.map((program: any) => (
                <ProgramCard key={program._id} {...program} id={program._id} />
              ))}
            </div>
          </div>
        </section>
      )}

      {/* Popular Poses */}
      {!loading && poses.length > 0 && (
        <section className="py-16 px-4 sm:px-6 lg:px-8 bg-neutral-50">
          <div className="max-w-6xl mx-auto">
            <h2 className="heading-2 text-center mb-12">Popular Poses</h2>
            <div className="grid md:grid-cols-3 gap-8">
              {poses.map((pose: any) => (
                <PoseCard key={pose._id} {...pose} id={pose._id} />
              ))}
            </div>
          </div>
        </section>
      )}

      {/* CTA Section */}
      <section className="py-16 px-4 sm:px-6 lg:px-8 bg-gradient-to-br from-primary-600 to-secondary-500">
        <div className="max-w-4xl mx-auto text-center">
          <h2 className="heading-2 text-white mb-6">Ready to Transform Your Wellness?</h2>
          <p className="text-white text-lg mb-8">Get started with a personalized yoga plan today</p>
          <motion.button
            whileHover={{ scale: 1.05 }}
            className="px-8 py-4 bg-white text-primary-600 rounded-lg font-semibold text-lg hover:bg-neutral-100"
          >
            Start Free Trial
          </motion.button>
        </div>
      </section>
    </div>
  )
}
