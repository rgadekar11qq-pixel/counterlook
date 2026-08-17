/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  darkMode: 'class',
  theme: {
    extend: {
      colors: {
        background: "#0A0B0E",
        surface: "#12141A",
        "surface-elevated": "#181B22",
        "surface-border": "#262A34",
        champagne: {
          DEFAULT: "#C8A87D",
          light: "#DFC29C",
          dark: "#9C7C54"
        },
        emerald: {
          accent: "#10B981"
        }
      },
      fontFamily: {
        sans: ['"Plus Jakarta Sans"', 'Inter', 'system-ui', 'sans-serif'],
        mono: ['"JetBrains Mono"', 'monospace'],
        editorial: ['"Playfair Display"', 'Georgia', 'serif']
      }
    },
  },
  plugins: [],
};
