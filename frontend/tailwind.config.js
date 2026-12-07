/** @type {import('tailwindcss').Config} */
export default {
  darkMode: 'class',
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        aerospace: {
          950: '#030712',
          900: '#0a0f1d',
          850: '#0f172a',
          800: '#111827',
          700: '#1e293b',
          600: '#334155',
        },
        accent: {
          teal: '#14b8a6',
          cyan: '#06b6d4',
          sky: '#38bdf8',
          amber: '#f59e0b',
          rose: '#f43f5e'
        }
      },
      animation: {
        'spin-slow': 'spin 12s linear infinite',
        'pulse-slow': 'pulse 3s cubic-bezier(0.4, 0, 0.6, 1) infinite',
      }
    },
  },
  plugins: [],
}
