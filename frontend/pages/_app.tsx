import type { AppProps } from 'next/app'
import { Inter, Poppins } from 'next/font/google'
import { Navbar } from '@/components/Navbar'
import '@/styles/globals.css'

const inter = Inter({ subsets: ['latin'], variable: '--font-inter' })
const poppins = Poppins({
  subsets: ['latin'],
  variable: '--font-poppins',
  weight: ['500', '600', '700'],
})

export default function App({ Component, pageProps }: AppProps) {
  return (
    <div className={`${inter.variable} ${poppins.variable} font-sans`}>
      <Navbar />
      <main className="min-h-screen">
        <Component {...pageProps} />
      </main>
    </div>
  )
}
