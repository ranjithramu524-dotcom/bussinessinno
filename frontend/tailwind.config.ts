import type { Config } from 'tailwindcss'

export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  darkMode: 'class',
  theme: {
    extend: {
      colors: {
        rural: {
          950: '#06130D',
          900: '#0B1E15',
          800: '#122D21',
          700: '#1B4332',
          600: '#2D6A4F',
          500: '#40916C',
          400: '#52B788',
          300: '#74C69D',
          200: '#B7E4C7',
          100: '#D8F3DC',
          50: '#F2F9F5',
        },
        earth: {
          900: '#2C1810',
          800: '#4A3728',
          700: '#6F4E37',
          600: '#7F5539',
          500: '#9C6644',
          400: '#B08968',
          300: '#DDB892',
          200: '#E6CCB2',
          100: '#EDE0D4',
          50: '#FBF9F4',
        },
        ai: {
          cyan: '#06B6D4',
          glow: '#22D3EE',
          dark: '#083344',
          emerald: '#10B981',
          amber: '#F59E0B',
        }
      },
      fontFamily: {
        sans: ['Plus Jakarta Sans', 'Inter', 'system-ui', 'sans-serif'],
        display: ['Outfit', 'Plus Jakarta Sans', 'sans-serif'],
      },
      animation: {
        'pulse-slow': 'pulse 4s cubic-bezier(0.4, 0, 0.6, 1) infinite',
        'spin-slow': 'spin 12s linear infinite',
        'float': 'float 6s ease-in-out infinite',
      },
      keyframes: {
        float: {
          '0%, 100%': { transform: 'translateY(0px)' },
          '50%': { transform: 'translateY(-10px)' },
        }
      }
    },
  },
  plugins: [],
} satisfies Config
