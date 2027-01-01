"use client"

import { useChat } from "@ai-sdk/react"
import { getToolName, isToolUIPart, type UIMessage } from "ai"
import { useState } from "react"
import Markdown from "react-markdown"

// ===== Types =====

type Part = UIMessage["parts"][number]

type Delivered = { name?: string; links?: Record<string, string> }

// ===== Helpers =====

async function upload(file: File): Promise<string> {
  const body = new FormData()
  body.append("file", file)
  const response = await fetch("/api/files", { method: "POST", body })
  const answer = await response.json()
  if (!response.ok) throw new Error(answer.error)
  return `[Attached file: ${answer.filename}, file_id: ${answer.id}]`
}

// ===== Components =====

function MessagePart({ part }: { part: Part }) {
  if (part.type === "text") return <Markdown>{part.text}</Markdown>
  if (!isToolUIPart(part)) return null
  if (part.state !== "output-available") return <p className="status">{getToolName(part).replace("_", " ")}…</p>
  const { links } = part.output as Delivered
  if (!links) return null
  return (
    <p className="files">
      {Object.entries(links).map(([kind, url]) => (
        <a key={kind} href={url}>
          Download {kind.toUpperCase()}
        </a>
      ))}
    </p>
  )
}

// ===== Main =====

export default function Page() {
  const { messages, sendMessage, status, error } = useChat()
  const [problem, setProblem] = useState("")
  const busy = status === "submitted" || status === "streaming"

  const send = async (event: React.FormEvent<HTMLFormElement>) => {
    event.preventDefault()
    const form = event.currentTarget
    const data = new FormData(form)
    const file = data.get("file") as File
    setProblem("")
    try {
      const attached = file.size ? `${await upload(file)}\n` : ""
      form.reset()
      await sendMessage({ text: `${attached}${data.get("text")}` })
    } catch (e) {
      setProblem((e as Error).message)
    }
  }

  return (
    <main>
      {messages.map((message) => (
        <article key={message.id} data-role={message.role}>
          {message.parts.map((part, i) => (
            <MessagePart key={i} part={part} />
          ))}
        </article>
      ))}
      {(error || problem) && <p role="alert">{problem || error?.message}</p>}
      <form onSubmit={send}>
        <textarea name="text" rows={3} required placeholder="Write a one-page proposal in Word for…" />
        <input name="file" type="file" />
        <button disabled={busy}>Send</button>
      </form>
    </main>
  )
}
