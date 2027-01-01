// Vercel AI SDK agent with Doconda's tools (any model).
// Run from typescript/: npm install && npm run ai-sdk
// Needs DOCONDA_API_KEY (https://doconda.com) and ANTHROPIC_API_KEY, or another provider's model and key

import { anthropic } from "@ai-sdk/anthropic"
import { docondaTools } from "@doconda/ai-sdk"
import { generateText, isStepCount } from "ai"

const { text } = await generateText({
  model: anthropic("claude-sonnet-5-5"), // or any other provider
  tools: docondaTools(),
  stopWhen: isStepCount(5),
  prompt: "Create a 5-slide presentation on our quarterly results",
})
console.log(text)
