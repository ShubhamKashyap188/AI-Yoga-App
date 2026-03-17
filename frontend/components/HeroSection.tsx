// Hero section component
'use client'

import { motion } from 'framer-motion'
import Link from 'next/link'

interface HeroProps {
  title: string
  subtitle: string
  ctaText?: string
  ctaHref?: string
  backgroundGradient?: boolean
}

export const HeroSection = ({
  title,
  subtitle,
  ctaText = 'Get Started',
  ctaHref = '/auth/register',
  backgroundGradient = true,
}: HeroProps) => {
  const containerVariants = {
    hidden: { opacity: 0 },
    visible: {
      opacity: 1,
      transition: {
        staggerChildren: 0.2,
        delayChildren: 0.3,
      },
    },
  }

  const itemVariants = {
    hidden: { opacity: 0, y: 20 },
    visible: {
      opacity: 1,
      y: 0,
      transition: { type: 'spring', stiffness: 100 },
    },
  }

  return (
    <section
      className={`relative py-20 px-4 sm:px-6 lg:px-8 ${
        backgroundGradient
          ? 'bg-gradient-to-br from-primary-50 via-white to-secondary-50'
          : 'bg-white'
      }`}
    >
      {/* Background decorations */}
      {backgroundGradient && (
        <>
          <div className="absolute top-40 right-10 w-72 h-72 bg-primary-200 rounded-full mix-blend-multiply filter blur-3xl opacity-20 animate-float" />
          <div className="absolute -bottom-8 left-20 w-72 h-72 bg-secondary-200 rounded-full mix-blend-multiply filter blur-3xl opacity-20 animate-float" />
        </>
      )}

      <motion.div
        variants={containerVariants}
        initial="hidden"
        animate="visible"
        className="max-w-4xl mx-auto text-center relative z-10"
      >
        <motion.h1 variants={itemVariants} className="heading-1 text-primary-900 mb-6">
          {title}
        </motion.h1>

        <motion.p variants={itemVariants} className="text-xl text-neutral-600 mb-8 max-w-2xl mx-auto">
          {subtitle}
        </motion.p>

        <motion.div variants={itemVariants} className="flex flex-col sm:flex-row gap-4 justify-center">
          <Link href={ctaHref} className="btn-primary">
            {ctaText}
          </Link>
          <Link href="/programs" className="btn-outline">
            Explore Programs
          </Link>
        </motion.div>
      </motion.div>
    </section>
  )
}
