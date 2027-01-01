import type { Metadata } from "next"
import "./globals.css"

// ===== Constants =====

export const metadata: Metadata = { title: "Chatbot with documents" }

// ===== Main =====

export default function Layout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  )
}
