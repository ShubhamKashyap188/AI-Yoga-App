// AI Coach page
'use client'

import { ChatInterface } from '@/components/ChatInterface'
import { HeroSection } from '@/components/HeroSection'

export default function AICoachPage() {
  return (
    <div>
      <HeroSection
        title="AI Yoga Coach"
        subtitle="Chat with your personalized AI coach to get yoga recommendations and create custom plans"
        backgroundGradient
      />

      <section className="py-12 px-4 sm:px-6 lg:px-8">
        <div className="max-w-4xl mx-auto">
          <div className="h-96 bg-white rounded-lg shadow-lg overflow-hidden">
            <ChatInterface />
          </div>

          {/* Tips */}
          <div className="mt-12">
            <h3 className="heading-3 mb-6">Chat Tips</h3>
            <div className="grid md:grid-cols-2 gap-6">
              {[
                {
                  tip: 'Ask for recommendations',
                  example: '"Which yoga helps back pain?"',
                },
                {
                  tip: 'Request custom plans',
                  example: '"Create a 7-day plan for flexibility"',
                },
                {
                  tip: 'Get pose instructions',
                  example: '"How do I do downward dog?"',
                },
                {
                  tip: 'Learn modifications',
                  example: '"How to modify this for beginners?"',
                },
              ].map((item, index) => (
                <div key={index} className="card">
                  <p className="font-semibold mb-2">{item.tip}</p>
                  <code className="text-sm bg-neutral-100 px-2 py-1 rounded text-primary-600">
                    {item.example}
                  </code>
                </div>
              ))}
            </div>
          </div>
        </div>
      </section>
    </div>
  )
}
