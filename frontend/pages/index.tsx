'use client'

import Link from 'next/link'
import { useEffect, useState } from 'react'
import { motion } from 'framer-motion'
import { Sparkles, CalendarCheck2, Bot, HeartPulse } from 'lucide-react'
import { yogaService, bookingService } from '@/services/api-services'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Badge } from '@/components/ui/badge'

interface FeaturedProgram {
  _id: string
  name: string
  description: string
  difficulty_level: string
  duration_days: number
}

interface FeaturedInstructor {
  _id: string
  name: string
  bio: string
  experience_years: number
  hourly_rate: number
}

export default function HomePage() {
  const [programs, setPrograms] = useState<FeaturedProgram[]>([])
  const [instructors, setInstructors] = useState<FeaturedInstructor[]>([])

  useEffect(() => {
    const loadHome = async () => {
      try {
        const [programRes, instructorRes] = await Promise.all([
          yogaService.getPrograms(undefined, 6),
          bookingService.getInstructors(4),
        ])
        setPrograms(programRes.data || [])
        setInstructors(instructorRes.data || [])
      } catch {
        setPrograms([])
        setInstructors([])
      }
    }

    loadHome()
  }, [])

  return (
    <div className="min-h-screen bg-neutral-50">
      <section className="relative overflow-hidden bg-gradient-to-br from-primary-50 via-white to-neutral-50 px-4 py-16 sm:px-6">
        <div className="mx-auto max-w-6xl">
          <motion.div initial={{ opacity: 0, y: 14 }} animate={{ opacity: 1, y: 0 }} className="max-w-3xl">
            <Badge>AI Yoga SaaS Platform</Badge>
            <h1 className="mt-4 text-4xl font-semibold text-neutral-900 sm:text-5xl">
              Build strength, calm, and consistency with guided yoga booking
            </h1>
            <p className="mt-4 text-lg text-neutral-600">
              Discover yoga programs, book certified instructors, and get personalized AI coaching in one platform.
            </p>
            <div className="mt-8 flex flex-wrap gap-3">
              <Link href="/bookings">
                <Button size="lg">Start Your Yoga Journey</Button>
              </Link>
              <Link href="/ai-coach">
                <Button size="lg" variant="outline">Talk to AI Coach</Button>
              </Link>
            </div>
          </motion.div>
        </div>
      </section>

      <section className="px-4 py-12 sm:px-6">
        <div className="mx-auto grid max-w-6xl gap-4 md:grid-cols-4">
          {[
            { title: 'Smart Recommendations', icon: <Sparkles size={18} />, text: 'AI plans based on your goals and level.' },
            { title: 'Easy Booking', icon: <CalendarCheck2 size={18} />, text: 'Book classes in 4 simple steps.' },
            { title: 'AI Coach', icon: <Bot size={18} />, text: 'Ask questions and get personalized guidance.' },
            { title: 'Wellness First', icon: <HeartPulse size={18} />, text: 'Programs for mobility, stress, and strength.' },
          ].map((item) => (
            <Card key={item.title}>
              <CardContent className="pt-5">
                <div className="mb-2 w-fit rounded-lg bg-primary-100 p-2 text-primary-700">{item.icon}</div>
                <p className="font-medium text-neutral-900">{item.title}</p>
                <p className="mt-1 text-sm text-neutral-600">{item.text}</p>
              </CardContent>
            </Card>
          ))}
        </div>
      </section>

      <section className="px-4 py-12 sm:px-6">
        <div className="mx-auto max-w-6xl">
          <div className="mb-6 flex items-center justify-between">
            <h2 className="text-2xl font-semibold text-neutral-900">Featured Yoga Programs</h2>
            <Link href="/programs" className="text-sm font-medium text-primary-700">View all</Link>
          </div>
          <div className="grid gap-4 md:grid-cols-3">
            {programs.map((program) => (
              <Card key={program._id}>
                <CardHeader>
                  <CardTitle>{program.name}</CardTitle>
                </CardHeader>
                <CardContent>
                  <p className="text-sm text-neutral-600">{program.description}</p>
                  <div className="mt-3 flex flex-wrap gap-2">
                    <Badge>{program.difficulty_level}</Badge>
                    <Badge variant="secondary">{program.duration_days} days</Badge>
                  </div>
                </CardContent>
              </Card>
            ))}
          </div>
        </div>
      </section>

      <section className="px-4 py-12 sm:px-6">
        <div className="mx-auto max-w-6xl">
          <div className="mb-6 flex items-center justify-between">
            <h2 className="text-2xl font-semibold text-neutral-900">Instructor Highlights</h2>
            <Link href="/bookings" className="text-sm font-medium text-primary-700">Book now</Link>
          </div>
          <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-4">
            {instructors.map((instructor) => (
              <Card key={instructor._id}>
                <CardContent className="pt-5">
                  <p className="font-semibold text-neutral-900">{instructor.name}</p>
                  <p className="mt-1 text-sm text-neutral-600">{instructor.bio}</p>
                  <p className="mt-2 text-xs text-neutral-500">
                    {instructor.experience_years} years • ${instructor.hourly_rate}/hr
                  </p>
                </CardContent>
              </Card>
            ))}
          </div>
        </div>
      </section>

    </div>
  )
}
