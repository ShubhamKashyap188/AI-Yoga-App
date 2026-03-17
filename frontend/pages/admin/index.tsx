'use client'

import { useEffect, useState } from 'react'
import { adminService } from '@/services/api-services'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { DashboardShell } from '@/components/DashboardShell'

interface Analytics {
  total_users: number
  total_poses: number
  total_programs: number
  total_instructors: number
  total_bookings: number
  upcoming_bookings: number
  completed_bookings: number
}

interface AdminProgram {
  _id: string
  name: string
  description: string
  image_url?: string
  category: string
  difficulty_level: string
  duration_days: number
  sessions_per_week: number
  total_sessions: number
  poses: string[]
  benefits: string[]
  price: number
}

interface AdminInstructor {
  _id: string
  name: string
  email: string
  bio: string
  image_url?: string
  specializations: string[]
  experience_years: number
  hourly_rate: number
}

interface AdminBooking {
  _id: string
  class_type: string
  status: string
  scheduled_time: string
}

interface ProgramForm {
  name: string
  description: string
  image_url: string
  difficulty_level: string
  category: string
  duration_days: string
  sessions_per_week: string
  total_sessions: string
  poses: string
  benefits: string
  price: string
}

interface InstructorForm {
  name: string
  email: string
  bio: string
  image_url: string
  specializations: string
  experience_years: string
  hourly_rate: string
}

const emptyProgramForm: ProgramForm = {
  name: '',
  description: '',
  image_url: '',
  difficulty_level: 'beginner',
  category: 'wellness',
  duration_days: '14',
  sessions_per_week: '3',
  total_sessions: '6',
  poses: 'Surya Namaskar',
  benefits: 'Consistency, Mobility',
  price: '49',
}

const emptyInstructorForm: InstructorForm = {
  name: '',
  email: '',
  bio: '',
  image_url: '',
  specializations: 'beginner, wellness',
  experience_years: '5',
  hourly_rate: '30',
}

export default function AdminPage() {
  const [analytics, setAnalytics] = useState<Analytics | null>(null)
  const [programs, setPrograms] = useState<AdminProgram[]>([])
  const [instructors, setInstructors] = useState<AdminInstructor[]>([])
  const [bookings, setBookings] = useState<AdminBooking[]>([])
  const [programForm, setProgramForm] = useState<ProgramForm>(emptyProgramForm)
  const [instructorForm, setInstructorForm] = useState<InstructorForm>(emptyInstructorForm)
  const [editingProgramId, setEditingProgramId] = useState<string | null>(null)
  const [editingInstructorId, setEditingInstructorId] = useState<string | null>(null)
  const [loading, setLoading] = useState(true)
  const [savingProgram, setSavingProgram] = useState(false)
  const [savingInstructor, setSavingInstructor] = useState(false)
  const [message, setMessage] = useState('')

  const parseCsv = (value: string): string[] =>
    value
      .split(',')
      .map((item) => item.trim())
      .filter(Boolean)

  const fileToDataUrl = (file: File): Promise<string> =>
    new Promise((resolve, reject) => {
      const reader = new FileReader()
      reader.onload = () => resolve(String(reader.result || ''))
      reader.onerror = () => reject(new Error('Failed to read file'))
      reader.readAsDataURL(file)
    })

  const loadData = async () => {
    setLoading(true)
    try {
      const [a, p, i, b] = await Promise.all([
        adminService.getAnalytics(),
        adminService.getPrograms(30),
        adminService.getInstructors(30),
        adminService.getBookings(50),
      ])
      setAnalytics(a.data)
      setPrograms(p.data || [])
      setInstructors(i.data || [])
      setBookings(b.data || [])
    } catch (error: unknown) {
      if (typeof error === 'object' && error && 'response' in error) {
        const detail = (error as { response?: { data?: { detail?: string } } }).response?.data?.detail
        setMessage(detail || 'Unable to load admin panel data.')
      } else {
        setMessage('Unable to load admin panel data.')
      }
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    loadData()
  }, [])

  const resetProgramForm = () => {
    setProgramForm(emptyProgramForm)
    setEditingProgramId(null)
  }

  const resetInstructorForm = () => {
    setInstructorForm(emptyInstructorForm)
    setEditingInstructorId(null)
  }

  const submitProgram = async () => {
    if (!programForm.name.trim() || !programForm.description.trim()) {
      setMessage('Program name and description are required.')
      return
    }

    const payload = {
      name: programForm.name.trim(),
      description: programForm.description.trim(),
      image_url: programForm.image_url.trim() || undefined,
      difficulty_level: programForm.difficulty_level,
      category: programForm.category,
      duration_days: Number(programForm.duration_days) || 14,
      sessions_per_week: Number(programForm.sessions_per_week) || 3,
      total_sessions: Number(programForm.total_sessions) || 6,
      poses: parseCsv(programForm.poses),
      benefits: parseCsv(programForm.benefits),
      price: Number(programForm.price) || 0,
    }

    setSavingProgram(true)
    try {
      if (editingProgramId) {
        await adminService.updateProgram(editingProgramId, payload)
        setMessage('Program updated successfully.')
      } else {
        await adminService.createProgram(payload)
        setMessage('Program created successfully.')
      }
      resetProgramForm()
      await loadData()
    } catch (error: unknown) {
      if (typeof error === 'object' && error && 'response' in error) {
        const detail = (error as { response?: { data?: { detail?: string } } }).response?.data?.detail
        setMessage(detail || 'Failed to save program.')
      } else {
        setMessage('Failed to save program.')
      }
    } finally {
      setSavingProgram(false)
    }
  }

  const submitInstructor = async () => {
    if (!instructorForm.name.trim() || !instructorForm.email.trim()) {
      setMessage('Instructor name and email are required.')
      return
    }

    const payload = {
      name: instructorForm.name.trim(),
      email: instructorForm.email.trim(),
      bio: instructorForm.bio.trim() || 'Certified yoga instructor',
      image_url: instructorForm.image_url.trim() || undefined,
      specializations: parseCsv(instructorForm.specializations),
      experience_years: Number(instructorForm.experience_years) || 1,
      hourly_rate: Number(instructorForm.hourly_rate) || 0,
    }

    setSavingInstructor(true)
    try {
      if (editingInstructorId) {
        await adminService.updateInstructor(editingInstructorId, payload)
        setMessage('Instructor updated successfully.')
      } else {
        await adminService.createInstructor(payload)
        setMessage('Instructor created successfully.')
      }
      resetInstructorForm()
      await loadData()
    } catch (error: unknown) {
      if (typeof error === 'object' && error && 'response' in error) {
        const detail = (error as { response?: { data?: { detail?: string } } }).response?.data?.detail
        setMessage(detail || 'Failed to save instructor.')
      } else {
        setMessage('Failed to save instructor.')
      }
    } finally {
      setSavingInstructor(false)
    }
  }

  const startProgramEdit = (program: AdminProgram) => {
    setEditingProgramId(program._id)
    setProgramForm({
      name: program.name,
      description: program.description || '',
      image_url: program.image_url || '',
      difficulty_level: program.difficulty_level || 'beginner',
      category: program.category || 'wellness',
      duration_days: String(program.duration_days || 14),
      sessions_per_week: String(program.sessions_per_week || 3),
      total_sessions: String(program.total_sessions || 6),
      poses: (program.poses || []).join(', '),
      benefits: (program.benefits || []).join(', '),
      price: String(program.price ?? 0),
    })
  }

  const startInstructorEdit = (instructor: AdminInstructor) => {
    setEditingInstructorId(instructor._id)
    setInstructorForm({
      name: instructor.name,
      email: instructor.email,
      bio: instructor.bio || '',
      image_url: instructor.image_url || '',
      specializations: (instructor.specializations || []).join(', '),
      experience_years: String(instructor.experience_years || 1),
      hourly_rate: String(instructor.hourly_rate ?? 0),
    })
  }

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="h-12 w-12 animate-spin rounded-full border-b-2 border-primary-600" />
      </div>
    )
  }

  return (
    <DashboardShell
      title="Admin Panel"
      subtitle="Manage yoga programs, instructors, bookings, and analytics."
    >
      <div className="mx-auto max-w-7xl space-y-6">
        {message && <p className="text-sm text-neutral-700">{message}</p>}

        <div className="grid gap-4 md:grid-cols-4">
          {[
            { label: 'Users', value: analytics?.total_users ?? 0 },
            { label: 'Programs', value: analytics?.total_programs ?? 0 },
            { label: 'Instructors', value: analytics?.total_instructors ?? 0 },
            { label: 'Bookings', value: analytics?.total_bookings ?? 0 },
          ].map((item) => (
            <Card key={item.label}>
              <CardContent className="pt-5">
                <p className="text-sm text-neutral-500">{item.label}</p>
                <p className="mt-2 text-2xl font-semibold text-neutral-900">{item.value}</p>
              </CardContent>
            </Card>
          ))}
        </div>

        <div className="grid gap-6 lg:grid-cols-2">
          <Card>
            <CardHeader>
              <CardTitle>{editingProgramId ? 'Edit Yoga Program' : 'Add Yoga Program'}</CardTitle>
            </CardHeader>
            <CardContent className="space-y-3">
              <Input
                placeholder="Program name"
                value={programForm.name}
                onChange={(e) => setProgramForm((prev) => ({ ...prev, name: e.target.value }))}
              />
              <Input
                placeholder="Program image URL"
                value={programForm.image_url}
                onChange={(e) => setProgramForm((prev) => ({ ...prev, image_url: e.target.value }))}
              />
              <Input
                type="file"
                accept="image/*"
                onChange={async (e) => {
                  const file = e.target.files?.[0]
                  if (!file) return
                  try {
                    const dataUrl = await fileToDataUrl(file)
                    setProgramForm((prev) => ({ ...prev, image_url: dataUrl }))
                  } catch {
                    setMessage('Failed to upload program image.')
                  }
                }}
              />
              {programForm.image_url && (
                <div
                  className="h-24 w-24 rounded-xl border border-neutral-200 bg-cover bg-center"
                  style={{ backgroundImage: `url(${programForm.image_url})` }}
                />
              )}
              <textarea
                value={programForm.description}
                onChange={(e) => setProgramForm((prev) => ({ ...prev, description: e.target.value }))}
                placeholder="Program description"
                className="w-full rounded-xl border border-neutral-300 bg-white px-3 py-2 text-sm text-neutral-900 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-primary-500"
                rows={3}
              />
              <div className="grid grid-cols-2 gap-2">
                <Input
                  placeholder="Difficulty"
                  value={programForm.difficulty_level}
                  onChange={(e) => setProgramForm((prev) => ({ ...prev, difficulty_level: e.target.value }))}
                />
                <Input
                  placeholder="Category"
                  value={programForm.category}
                  onChange={(e) => setProgramForm((prev) => ({ ...prev, category: e.target.value }))}
                />
                <Input
                  placeholder="Duration days"
                  type="number"
                  value={programForm.duration_days}
                  onChange={(e) => setProgramForm((prev) => ({ ...prev, duration_days: e.target.value }))}
                />
                <Input
                  placeholder="Sessions/week"
                  type="number"
                  value={programForm.sessions_per_week}
                  onChange={(e) => setProgramForm((prev) => ({ ...prev, sessions_per_week: e.target.value }))}
                />
                <Input
                  placeholder="Total sessions"
                  type="number"
                  value={programForm.total_sessions}
                  onChange={(e) => setProgramForm((prev) => ({ ...prev, total_sessions: e.target.value }))}
                />
                <Input
                  placeholder="Price"
                  type="number"
                  value={programForm.price}
                  onChange={(e) => setProgramForm((prev) => ({ ...prev, price: e.target.value }))}
                />
              </div>
              <Input
                placeholder="Poses (comma separated)"
                value={programForm.poses}
                onChange={(e) => setProgramForm((prev) => ({ ...prev, poses: e.target.value }))}
              />
              <Input
                placeholder="Benefits (comma separated)"
                value={programForm.benefits}
                onChange={(e) => setProgramForm((prev) => ({ ...prev, benefits: e.target.value }))}
              />
              <div className="flex gap-2">
                <Button onClick={submitProgram} disabled={savingProgram}>
                  {savingProgram ? 'Saving...' : editingProgramId ? 'Update Program' : 'Add Program'}
                </Button>
                {editingProgramId && (
                  <Button variant="outline" onClick={resetProgramForm}>
                    Cancel Edit
                  </Button>
                )}
              </div>

              <div className="space-y-2 pt-2">
                {programs.slice(0, 8).map((program) => (
                  <div key={program._id} className="rounded-xl border border-neutral-200 p-3 text-sm">
                    <div className="flex items-center justify-between gap-2">
                      <div>
                        <p className="font-medium text-neutral-900">{program.name}</p>
                        <p className="text-neutral-600">{program.category} • {program.difficulty_level}</p>
                      </div>
                      <Button size="sm" variant="outline" onClick={() => startProgramEdit(program)}>
                        Edit
                      </Button>
                    </div>
                  </div>
                ))}
              </div>
            </CardContent>
          </Card>

          <Card>
            <CardHeader>
              <CardTitle>{editingInstructorId ? 'Edit Instructor' : 'Add Instructor'}</CardTitle>
            </CardHeader>
            <CardContent className="space-y-3">
              <Input
                placeholder="Instructor name"
                value={instructorForm.name}
                onChange={(e) => setInstructorForm((prev) => ({ ...prev, name: e.target.value }))}
              />
              <Input
                placeholder="Instructor image URL"
                value={instructorForm.image_url}
                onChange={(e) => setInstructorForm((prev) => ({ ...prev, image_url: e.target.value }))}
              />
              <Input
                type="file"
                accept="image/*"
                onChange={async (e) => {
                  const file = e.target.files?.[0]
                  if (!file) return
                  try {
                    const dataUrl = await fileToDataUrl(file)
                    setInstructorForm((prev) => ({ ...prev, image_url: dataUrl }))
                  } catch {
                    setMessage('Failed to upload instructor image.')
                  }
                }}
              />
              {instructorForm.image_url && (
                <div
                  className="h-24 w-24 rounded-xl border border-neutral-200 bg-cover bg-center"
                  style={{ backgroundImage: `url(${instructorForm.image_url})` }}
                />
              )}
              <Input
                placeholder="Instructor email"
                value={instructorForm.email}
                onChange={(e) => setInstructorForm((prev) => ({ ...prev, email: e.target.value }))}
              />
              <textarea
                value={instructorForm.bio}
                onChange={(e) => setInstructorForm((prev) => ({ ...prev, bio: e.target.value }))}
                placeholder="Instructor bio"
                className="w-full rounded-xl border border-neutral-300 bg-white px-3 py-2 text-sm text-neutral-900 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-primary-500"
                rows={3}
              />
              <Input
                placeholder="Specializations (comma separated)"
                value={instructorForm.specializations}
                onChange={(e) => setInstructorForm((prev) => ({ ...prev, specializations: e.target.value }))}
              />
              <div className="grid grid-cols-2 gap-2">
                <Input
                  placeholder="Experience years"
                  type="number"
                  value={instructorForm.experience_years}
                  onChange={(e) => setInstructorForm((prev) => ({ ...prev, experience_years: e.target.value }))}
                />
                <Input
                  placeholder="Hourly rate"
                  type="number"
                  value={instructorForm.hourly_rate}
                  onChange={(e) => setInstructorForm((prev) => ({ ...prev, hourly_rate: e.target.value }))}
                />
              </div>
              <div className="flex gap-2">
                <Button onClick={submitInstructor} disabled={savingInstructor}>
                  {savingInstructor ? 'Saving...' : editingInstructorId ? 'Update Instructor' : 'Add Instructor'}
                </Button>
                {editingInstructorId && (
                  <Button variant="outline" onClick={resetInstructorForm}>
                    Cancel Edit
                  </Button>
                )}
              </div>

              <div className="space-y-2 pt-2">
                {instructors.slice(0, 8).map((instructor) => (
                  <div key={instructor._id} className="rounded-xl border border-neutral-200 p-3 text-sm">
                    <div className="flex items-center justify-between gap-2">
                      <div>
                        <p className="font-medium text-neutral-900">{instructor.name}</p>
                        <p className="text-neutral-600">{instructor.experience_years} years • ${instructor.hourly_rate}/hr</p>
                      </div>
                      <Button size="sm" variant="outline" onClick={() => startInstructorEdit(instructor)}>
                        Edit
                      </Button>
                    </div>
                  </div>
                ))}
              </div>
            </CardContent>
          </Card>
        </div>

        <Card>
          <CardHeader>
            <CardTitle>Recent Bookings</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="space-y-2">
              {bookings.slice(0, 12).map((booking) => (
                <div key={booking._id} className="rounded-xl border border-neutral-200 p-3 text-sm text-neutral-700">
                  {booking.class_type} • {booking.status} • {new Date(booking.scheduled_time).toLocaleString()}
                </div>
              ))}
              {bookings.length === 0 && <p className="text-sm text-neutral-500">No bookings available.</p>}
            </div>
          </CardContent>
        </Card>
      </div>
    </DashboardShell>
  )
}
