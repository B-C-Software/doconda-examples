// Mastra agent with Doconda's tools.
// Run from typescript/: npm install && npm run mastra
// Needs DOCONDA_API_KEY (https://doconda.com) and ANTHROPIC_API_KEY, or another provider's model and key

import { Agent } from "@mastra/core/agent"
import { createTool } from "@mastra/core/tools"
import { Doconda } from "@doconda/sdk"

const doconda = new Doconda()
const tools = Object.fromEntries(
  doconda.tools().map((t) => [
    t.name,
    createTool({
      id: t.name,
      description: t.description,
      inputSchema: t.inputSchema,
      execute: (input) => t.run(input as Record<string, unknown>),
    }),
  ]),
)

const agent = new Agent({
  id: "documents",
  name: "Documents",
  instructions: "You convert, create and edit documents with Doconda.",
  model: "anthropic/claude-sonnet-5-5", // or any other provider
  tools,
})

const { text } = await agent.generate("Create a 5-slide presentation on our quarterly results")
console.log(text)
