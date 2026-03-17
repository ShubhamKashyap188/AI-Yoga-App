'use client'

import { useEffect, useMemo, useState } from 'react'
import { useRouter } from 'next/navigation'
import { bookingService, yogaService } from '@/services/api-services'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Input } from '@/components/ui/input'
import { Button } from '@/components/ui/button'
import { Badge } from '@/components/ui/badge'
import { DashboardShell } from '@/components/DashboardShell'
import { isAuthenticated } from '@/utils/auth'

interface Program {
  _id: string
  name: string
  description: string
  difficulty_level: string
  duration_days: number
}

interface Instructor {
  _id: string
  name: string
  bio: string
  specializations: string[]
  hourly_rate: number
  experience_years: number
}

export default function BookingPage() {
  const router = useRouter()
  const [programs, setPrograms] = useState<Program[]>([])
  const [instructors, setInstructors] = useState<Instructor[]>([])
  const [slots, setSlots] = useState<string[]>([])
  const [loading, setLoading] = useState(true)
  const [submitting, setSubmitting] = useState(false)
  const [message, setMessage] = useState('')

  const [programId, setProgramId] = useState('')
  const [instructorId, setInstructorId] = useState('')
  const [date, setDate] = useState('')
  const [time, setTime] = useState('')

  useEffect(() => {
    if (!isAuthenticated()) {
      router.push('/auth/login')
      return
    }

    const loadInitial = async () => {
      try {
        const [programRes, instructorRes] = await Promise.all([
          yogaService.getPrograms(undefined, 20),
          bookingService.getInstructors(20),
        ])

        setPrograms(programRes.data || [])
        setInstructors(instructorRes.data || [])
      } catch {
        setMessage('Unable to load booking data. Please try again.')
      } finally {
        setLoading(false)
      }
    }

    loadInitial()
  }, [router])

  useEffect(() => {
    const loadSlots = async () => {
      if (!instructorId || !date) {
        setSlots([])
        setTime('')
        return
      }

      try {
        const response = await bookingService.getAvailableSlots(instructorId, date)
        setSlots(response.data || [])
      } catch {
        setSlots([])
      }
    }

    loadSlots()
  }, [instructorId, date])

  const selectedProgram = useMemo(
    () => programs.find((item) => item._id === programId),
    [programId, programs]
  )
  const selectedInstructor = useMemo(
    () => instructors.find((item) => item._id === instructorId),
    [instructorId, instructors]
  )

  const handleConfirm = async () => {
    if (!programId || !instructorId || !date || !time) {
      setMessage('Please complete all booking steps before confirming.')
      return
    }

    setSubmitting(true)
    setMessage('')
    try {
      const scheduledISO = new Date(`${date}T${time}:00`).toISOString()
      await bookingService.createBooking({
        instructor_id: instructorId,
        class_type: selectedProgram?.name || 'Yoga Session',
        scheduled_time: scheduledISO,
        duration_minutes: 60,
      })
      setMessage('Booking confirmed successfully.')
      setTime('')
    } catch (error: unknown) {
      if (typeof error === 'object' && error && 'response' in error) {
        const detail = (error as { response?: { data?: { detail?: string } } }).response?.data?.detail
        setMessage(detail || 'Failed to confirm booking.')
      } else {
        setMessage('Failed to confirm booking.')
      }
    } finally {
      setSubmitting(false)
    }
  }

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="h-12 w-12 animate-spin rounded-full border-b-2 border-primary-600" />
      </div>
    )
  }

  return (
    <DashboardShell title="Yoga Booking" subtitle="Book your yoga class in 4 simple steps.">
      <div className="mx-auto max-w-6xl space-y-6">
        <div className="grid gap-6 lg:grid-cols-2">
          <Card>
            <CardHeader>
              <CardTitle>Step 1 • Choose Yoga Program</CardTitle>
            </CardHeader>
            <CardContent className="space-y-3">
              {programs.map((program) => (
                <button
                  key={program._id}
                  onClick={() => setProgramId(program._id)}
                  className={`w-full rounded-xl border p-4 text-left transition-colors ${
                    programId === program._id
                      ? 'border-primary-500 bg-primary-50'
                      : 'border-neutral-200 bg-white hover:bg-neutral-50'
                  }`}
                >
                  <p className="font-medium text-neutral-900">{program.name}</p>
                  <p className="mt-1 text-sm text-neutral-600">{program.description}</p>
                  <div className="mt-2 flex gap-2">
                    <Badge>{program.difficulty_level}</Badge>
                    <Badge variant="secondary">{program.duration_days} days</Badge>
                  </div>
                </button>
              ))}
            </CardContent>
          </Card>

          <Card>
            <CardHeader>
              <CardTitle>Step 2 • Choose Instructor</CardTitle>
            </CardHeader>
            <CardContent className="space-y-3">
              {instructors.map((instructor) => (
                <button
                  key={instructor._id}
                  onClick={() => setInstructorId(instructor._id)}
                  className={`w-full rounded-xl border p-4 text-left transition-colors ${
                    instructorId === instructor._id
                      ? 'border-primary-500 bg-primary-50'
                      : 'border-neutral-200 bg-white hover:bg-neutral-50'
                  }`}
                >
                  <p className="font-medium text-neutral-900">{instructor.name}</p>
                  <p className="mt-1 text-sm text-neutral-600">{instructor.bio}</p>
                  <div className="mt-2 flex flex-wrap gap-2">
                    {instructor.specializations.slice(0, 3).map((s) => (
                      <Badge key={s} variant="secondary">{s}</Badge>
                    ))}
                    <Badge variant="outline">{instructor.experience_years} yrs</Badge>
                  </div>
                </button>
              ))}
            </CardContent>
          </Card>
        </div>

        <Card>
          <CardHeader>
            <CardTitle>Step 3 • Select Date and Time</CardTitle>
          </CardHeader>
          <CardContent className="grid gap-4 md:grid-cols-2">
            <div>
              <label className="mb-2 block text-sm font-medium text-neutral-700">Date</label>
              <Input type="date" value={date} onChange={(e) => setDate(e.target.value)} min={new Date().toISOString().split('T')[0]} />
            </div>

            <div>
              <label className="mb-2 block text-sm font-medium text-neutral-700">Available Slots</label>
              <div className="flex flex-wrap gap-2">
                {slots.length > 0 ? (
                  slots.map((slot) => (
                    <Button
                      key={slot}
                      variant={time === slot ? 'default' : 'outline'}
                      size="sm"
                      onClick={() => setTime(slot)}
                    >
                      {slot}
                    </Button>
                  ))
                ) : (
                  <p className="text-sm text-neutral-500">Select instructor and date to view available slots.</p>
                )}
              </div>
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardHeader>
            <CardTitle>Step 4 • Confirm Booking</CardTitle>
          </CardHeader>
          <CardContent className="space-y-4">
            <div className="grid gap-2 text-sm text-neutral-700">
              <p><span className="font-medium">Program:</span> {selectedProgram?.name || 'Not selected'}</p>
              <p><span className="font-medium">Instructor:</span> {selectedInstructor?.name || 'Not selected'}</p>
              <p><span className="font-medium">Date:</span> {date || 'Not selected'}</p>
              <p><span className="font-medium">Time:</span> {time || 'Not selected'}</p>
            </div>
            <Button onClick={handleConfirm} disabled={submitting} className="w-full md:w-auto">
              {submitting ? 'Confirming...' : 'Confirm Booking'}
            </Button>
            {message && <p className="text-sm text-neutral-700">{message}</p>}
          </CardContent>
        </Card>
      </div>
    </DashboardShell>
  )
}
