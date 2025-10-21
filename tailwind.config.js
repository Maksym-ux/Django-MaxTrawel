/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./main/templates/**/*.html",
  ],
  theme: {
    extend: {
      colors: {
        primary: "#1e3a8a",
        accent: "#2563eb",
        success: "#10b981",
        background: "#f3f4f6"
      },
    },
  },
  plugins: [
    require('@tailwindcss/forms'),
  ],
}


