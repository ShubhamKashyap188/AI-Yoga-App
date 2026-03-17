'use client'

import Link from 'next/link'
import { ReactNode } from 'react'
import { LayoutDashboard, CalendarCheck, Bot, Library, Shield } from 'lucide-react'

interface DashboardShellProps {
  title: string
  subtitle?: string
  children: ReactNode
}

export const DashboardShell = ({ title, subtitle, children }: DashboardShellProps) => {
  const items = [
    { label: 'Dashboard', href: '/dashboard', icon: <LayoutDashboard size={16} /> },
    { label: 'Bookings', href: '/bookings', icon: <CalendarCheck size={16} /> },
    { label: 'Pose Library', href: '/poses', icon: <Library size={16} /> },
    { label: 'AI Coach', href: '/ai-coach', icon: <Bot size={16} /> },
    { label: 'Admin', href: '/admin', icon: <Shield size={16} /> },
  ]

  return (
    <div className="min-h-screen bg-neutral-50 lg:grid lg:grid-cols-[240px_1fr]">
      <aside className="hidden border-r border-neutral-200 bg-white p-4 lg:block">
        <div className="mb-6">
          <p className="text-lg font-semibold text-neutral-900">Yoga Flow</p>
          <p className="text-xs text-neutral-500">SaaS Console</p>
        </div>
        <nav className="space-y-1">
          {items.map((item) => (
            <Link
              key={item.href}
              href={item.href}
              className="flex items-center gap-2 rounded-xl px-3 py-2 text-sm text-neutral-700 hover:bg-neutral-100"
            >
              {item.icon}
              {item.label}
            </Link>
          ))}
        </nav>
      </aside>

      <main>
        <div className="border-b border-neutral-200 bg-white px-4 py-4 sm:px-6">
          <h1 className="text-2xl font-semibold text-neutral-900">{title}</h1>
          {subtitle && <p className="mt-1 text-sm text-neutral-600">{subtitle}</p>}
        </div>
        <div className="px-4 py-6 sm:px-6">{children}</div>
      </main>
    </div>
  )
}
