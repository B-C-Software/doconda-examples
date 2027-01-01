# n8n workflows

In n8n, create a workflow and choose **⋯** → **Import from file**.

| Workflow | What it does |
| - | - |
| [`notes-to-word-report.json`](notes-to-word-report.json) | A form takes a title and rough notes, an AI model writes the report, and Doconda returns it as an editable Word file (or a PDF) |

It uses only nodes that come with n8n. You need:

- A credential for your AI model. The workflow has the OpenAI node; replace it with any other chat model.
- A _Bearer Auth_ credential with your Doconda API key from [doconda.com/app](https://doconda.com/app).

Each report costs €0.05 in Doconda: `quality: "instant"` lays out the text with no AI.

Tested on n8n 3.7.9, with Claude Sonnet 5.5 behind the OpenAI node. Very short notes, a wrong API key and a model that is down end with a message in the form.

For the Doconda node and the MCP server in n8n, see the [n8n guide](https://docs.doconda.com/agents/n8n).
