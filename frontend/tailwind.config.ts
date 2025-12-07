import type { Config } from "tailwindcss";

const config: Config = {
  content: [
    "./pages/**/*.{js,ts,jsx,tsx,mdx}",
    "./components/**/*.{js,ts,jsx,tsx,mdx}",
    "./app/**/*.{js,ts,jsx,tsx,mdx}",
  ],
  theme: {
    extend: {
      colors: {
        background: "var(--background)",
        foreground: "var(--foreground)",
        "physical-ai-blue": "#2563eb", // Standard Blue-600
        "physical-ai-cyan": "#06b6d4", // Standard Cyan-500
      },
    },
  },
  plugins: [],
};
export default config;
