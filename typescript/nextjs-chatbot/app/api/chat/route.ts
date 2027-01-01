import { convertToModelMessages, stepCountIs, streamText, type UIMessage } from "ai"
import { docondaTools } from "@doconda/ai-sdk"

// ===== Constants =====

export const maxDuration = 300

const MODEL = process.env.MODEL ?? "anthropic/claude-sonnet-5.5"

const SYSTEM = `You help the user with documents.
Write the content yourself in Markdown and pass it to create_document; the file is ready in seconds.
The app shows the download buttons: don't repeat the links.`

// ===== Main =====

export async function POST(request: Request) {
  const { messages }: { messages: UIMessage[] } = await request.json()
  const tools = docondaTools({ only: ["read_file", "create_document", "edit_document", "convert_file"] })
  const result = streamText({
    model: MODEL,
    system: SYSTEM,
    messages: await convertToModelMessages(messages, { tools }),
    tools,
    stopWhen: stepCountIs(10),
  })
  return result.toUIMessageStreamResponse()
}
