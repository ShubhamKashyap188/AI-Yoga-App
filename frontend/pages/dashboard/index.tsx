'use client'

import { useEffect, useMemo, useState } from 'react'
import { useRouter } from 'next/navigation'
import { bookingService, authService } from '@/services/api-services'
import { isAuthenticated } from '@/utils/auth'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { DashboardShell } from '@/components/DashboardShell'

interface Booking {
  _id: string
  class_type: string
  status: string
  scheduled_time: string
}

interface UserProfile {
  full_name?: string
}

export default function DashboardPage() {
  const router = useRouter()
  const [profile, setProfile] = useState<UserProfile | null>(null)
  const [bookings, setBookings] = useState<Booking[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const loadDashboard = async () => {
      if (!isAuthenticated()) {
        router.push('/auth/login')
        return
      }

      try {
        const [profileRes, bookingsRes] = await Promise.all([
          authService.getProfile(),
          bookingService.getMyBookings(),
        ])
        setProfile(profileRes.data)
        setBookings(bookingsRes.data || [])
      } catch {
        router.push('/auth/login')
      } finally {
        setLoading(false)
      }
    }

    loadDashboard()
  }, [router])

  const upcoming = useMemo(
    () => bookings.filter((item) => new Date(item.scheduled_time) >= new Date()),
    [bookings]
  )
  const completed = useMemo(
    () => bookings.filter((item) => item.status === 'completed'),
    [bookings]
  )

  const weeklyProgress = [20, 45, 60, 80, 40, 70, 90]

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="h-12 w-12 animate-spin rounded-full border-b-2 border-primary-600" />
      </div>
    )
  }

  return (
    <DashboardShell
      title={`Welcome, ${profile?.full_name || 'Yogi'}`}
      subtitle="Track your routine, bookings, and progress."
    >
      <div className="mx-auto max-w-7xl space-y-6">

        <div className="grid gap-4 md:grid-cols-4">
          {[
            { label: "Today's Routine", value: 'Morning Flow' },
            { label: 'Upcoming Bookings', value: String(upcoming.length) },
            { label: 'Completed Sessions', value: String(completed.length) },
            { label: 'Progress Score', value: `${Math.min(100, completed.length * 10)}%` },
          ].map((stat) => (
            <Card key={stat.label}>
              <CardContent className="pt-5">
                <p className="text-sm text-neutral-500">{stat.label}</p>
                <p className="mt-2 text-xl font-semibold text-neutral-900">{stat.value}</p>
              </CardContent>
            </Card>
          ))}
        </div>

        <div className="grid gap-6 lg:grid-cols-2">
          <Card>
            <CardHeader>
              <CardTitle>Upcoming Bookings</CardTitle>
            </CardHeader>
            <CardContent>
              <div className="space-y-2">
                {upcoming.slice(0, 8).map((booking) => (
                  <div key={booking._id} className="rounded-xl border border-neutral-200 p-3 text-sm text-neutral-700">
                    {booking.class_type} • {new Date(booking.scheduled_time).toLocaleString()}
                  </div>
                ))}
                {upcoming.length === 0 && <p className="text-sm text-neutral-500">No upcoming sessions.</p>}
              </div>
            </CardContent>
          </Card>

          <Card>
            <CardHeader>
              <CardTitle>Progress Chart</CardTitle>
            </CardHeader>
            <CardContent>
              <div className="flex h-40 items-end gap-2 rounded-xl bg-neutral-50 p-3">
                {weeklyProgress.map((value, index) => (
                  <div key={index} className="flex-1 rounded-md bg-primary-200">
                    <div className="w-full rounded-md bg-primary-600" style={{ height: `${value}%` }} />
                  </div>
                ))}
              </div>
              <p className="mt-3 text-xs text-neutral-500">Last 7 days consistency trend</p>
            </CardContent>
          </Card>
        </div>
      </div>
    </DashboardShell>
  )
}
