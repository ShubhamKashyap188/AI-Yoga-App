# Frontend README

# Next.js Yoga Platform Frontend

A modern, mobile-first React/Next.js frontend for the AI-powered Yoga Platform with beautiful animations, responsive design, and PWA support.

## Features

- ✅ Mobile-first responsive design
- ✅ Progressive Web App (PWA)
- ✅ Framer Motion animations
- ✅ Real-time AI chat interface
- ✅ TypeScript support
- ✅ Tailwind CSS styling
- ✅ SEO optimized
- ✅ Dark mode ready

## Quick Start

### Prerequisites
- Node.js 18+
- NPM or Yarn

### Installation

```bash
# Install dependencies
npm install

# Setup environment
cp .env.example .env.local
# Edit .env.local with your API URL

# Run development server
npm run dev
```

Application will be available at `http://localhost:3000`

## Project Structure

```
frontend/
├── pages/               # App pages and routes
│   ├── page.tsx        # Home page
│   ├── programs/       # Programs listing
│   ├── poses/          # Poses library
│   ├── ai-coach/       # AI chat page
│   ├── auth/           # Auth pages
│   │   ├── login/
│   │   └── register/
│   ├── dashboard/      # User dashboard
│   └── layout.tsx      # Root layout
├── components/         # Reusable React components
│   ├── Navbar.tsx
│   ├── HeroSection.tsx
│   ├── ProgramCard.tsx
│   ├── PoseCard.tsx
│   ├── ChatInterface.tsx
│   ├── Button.tsx
│   └── Badge.tsx
├── services/           # API client services
│   └── api-services.ts
├── utils/              # Utility functions
│   ├── api.ts          # Axios setup
│   ├── auth.ts         # Auth utilities
│   └── helpers.ts      # Helper functions
├── hooks/              # Custom React hooks
│   ├── useStore.ts     # Zustand store
│   └── useApi.ts       # API hook
├── styles/             # Tailwind CSS
│   └── globals.css
├── public/             # Static assets
│   └── manifest.json   # PWA manifest
├── package.json
├── next.config.ts
├── tailwind.config.ts
└── tsconfig.json
```

## Available Commands

```bash
# Development
npm run dev           # Run dev server with hot reload

# Production
npm run build         # Build for production
npm start            # Run production build

# Code Quality
npm run lint         # Run ESLint
npm run type-check   # Run TypeScript type checking
```

## Environment Variables

```env
# API Configuration
NEXT_PUBLIC_API_URL=http://localhost:8000

# App Configuration
NEXT_PUBLIC_APP_NAME=Yoga Flow
NEXT_PUBLIC_APP_VERSION=1.0.0
```

## Pages

### Public Pages
- `/` - Home page with hero and featured content
- `/programs` - Browse yoga programs
- `/poses` - Yoga pose library with search
- `/ai-coach` - AI yoga coach chatbot
- `/auth/login` - User login
- `/auth/register` - User registration

### Protected Pages
- `/dashboard` - User dashboard
- `/dashboard/bookings` - My bookings
- `/dashboard/sessions` - Session history

## Components

### Key Components

**Navbar**
- Responsive navigation
- Mobile hamburger menu
- Auth button links

**HeroSection**
- Customizable hero banner
- Background gradient
- Call-to-action buttons

**Cards**
- ProgramCard - Display yoga programs
- PoseCard - Display yoga poses
- Generic Card component

**ChatInterface**
- Real-time AI chat
- Message history
- Loading states
- Smooth animations

## Styling

### Colors
- **Primary:** Green (#22c55e)
- **Secondary:** Amber (#fbbf24)
- **Neutral:** Stone palette

### Responsive Breakpoints
- Mobile: 320px+
- Tablet: 768px+
- Desktop: 1024px+

### Custom Classes

```css
.btn-primary    /* Green primary button */
.btn-secondary  /* Amber secondary button */
.btn-outline    /* Outlined button */
.card           /* Card with shadow */
.heading-1/2/3  /* Typography headings */
```

## Authentication Flow

1. User registers with email/password
2. Backend returns JWT tokens
3. Tokens stored in localStorage
4. API calls include Authorization header
5. Token refresh on expiry
6. Logout clears tokens

## API Integration

### API Services

```typescript
// Authentication
authService.register(data)
authService.login(email, password)
authService.refreshToken(token)

// Yoga
yogaService.getPoses(difficulty, limit)
yogaService.getPrograms(category, limit)
yogaService.generateYogaPlan(data)

// Bookings
bookingService.getMyBookings()
bookingService.createBooking(data)
bookingService.getInstructors()

// AI
aiService.chat(message, context)
```

## PWA Features

The app is configured as a PWA:
- Install as native app on mobile
- Works offline (with service worker setup)
- App icons for home screen
- Responsive across devices

### To enable PWA:
1. Need HTTPS for production
2. Service worker registration
3. Install prompt configuration

## Performance

- Static optimization with Next.js
- Image optimization
- Code splitting per route
- CSS optimization via Tailwind
- Framer Motion for smooth animations

## Development Tips

### Hot Reload
Changes are automatically reflected in the browser during development.

### Browser DevTools
- React DevTools extension
- Redux DevTools (if Redux added)
- Network tab for API calls

### Debugging
```javascript
// In browser console
localStorage.getItem('access_token')
localStorage.getItem('user')
```

## Deployment

### Vercel (Recommended)
```bash
vercel
```

### Other Platforms
- Netlify
- GitHub Pages
- AWS Amplify
- Google Cloud Run

## Build Output

```bash
npm run build
# Generates:
# - .next/ folder with optimized build
# - Ready for production deployment
# - Static export option available
```

## Troubleshooting

**Can't reach backend:**
- Check `NEXT_PUBLIC_API_URL` in .env.local
- Ensure backend is running
- Check CORS settings in backend

**TypeScript errors:**
```bash
npm run type-check
```

**Build fails:**
```bash
rm -rf .next
npm install
npm run build
```

## License

MIT

## Author

Built with ❤️ for yoga lovers
