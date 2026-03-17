'use client'

import { useState } from 'react'
import Link from 'next/link'
import { Menu, X } from 'lucide-react'
import { motion } from 'framer-motion'

export const Navbar = () => {
  const [isOpen, setIsOpen] = useState(false)

  const menuItems = [
    { label: 'Home', href: '/' },
    { label: 'Bookings', href: '/bookings' },
    { label: 'Programs', href: '/programs' },
    { label: 'Poses', href: '/poses' },
    { label: 'AI Coach', href: '/ai-coach' },
    { label: 'Dashboard', href: '/dashboard' },
  ]

  return (
    <nav className="sticky top-0 z-50 border-b border-neutral-200 bg-white/95 backdrop-blur">
      <div className="mx-auto flex h-16 max-w-5xl items-center justify-between px-4 sm:px-6">
        <Link href="/" className="flex items-center gap-2">
          <div className="flex h-9 w-9 items-center justify-center rounded-xl bg-primary-600 text-sm font-semibold text-white">
            Y
          </div>
          <div>
            <p className="text-sm font-semibold leading-tight text-neutral-900">Yoga Flow</p>
            <p className="text-xs leading-tight text-neutral-500">Yoga Platform</p>
          </div>
        </Link>

        <div className="hidden items-center gap-6 md:flex">
          {menuItems.map((item) => (
            <Link key={item.href} href={item.href} className="text-sm text-neutral-600 hover:text-neutral-900">
              {item.label}
            </Link>
          ))}
          <Link
            href="/auth/login"
            className="rounded-xl border border-neutral-300 px-3 py-2 text-sm font-medium text-neutral-700"
          >
            Login
          </Link>
        </div>

        <button
          className="inline-flex rounded-lg p-2 text-neutral-700 md:hidden"
          onClick={() => setIsOpen((state) => !state)}
          aria-label="Toggle menu"
        >
          {isOpen ? <X size={20} /> : <Menu size={20} />}
        </button>
      </div>

      {isOpen && (
        <motion.div
          initial={{ opacity: 0, y: -8 }}
          animate={{ opacity: 1, y: 0 }}
          className="border-t border-neutral-200 bg-white px-4 py-3 md:hidden"
        >
          <div className="flex flex-col gap-2">
            {menuItems.map((item) => (
              <Link
                key={item.href}
                href={item.href}
                onClick={() => setIsOpen(false)}
                className="rounded-lg px-3 py-2 text-sm text-neutral-700 hover:bg-neutral-100"
              >
                {item.label}
              </Link>
            ))}
            <Link
              href="/auth/login"
              onClick={() => setIsOpen(false)}
              className="mt-1 rounded-lg bg-primary-600 px-3 py-2 text-center text-sm font-medium text-white"
            >
              Login
            </Link>
          </div>
        </motion.div>
      )}
    </nav>
  )
}
