# n8n workflows

In n8n, create a workflow and choose **⋯** → **Import from file**.

| Workflow | What it does |
| - | - |
| [`notes-to-word-report.json`](notes-to-word-report.json) | A form takes a title and rough notes, an AI model writes the report, and Doconda returns it as an editable Word file (or a PDF) |
| [`recording-to-word-minutes.json`](recording-to-word-minutes.json) | A form takes a voice note, a call or a video, Doconda writes down what is said, an AI model writes the minutes, and Doconda returns them as an editable Word file |
| [`email-files-to-google-sheets.json`](email-files-to-google-sheets.json) | Each file attached to a new Gmail message (PDF, scan, photo, Word or Excel) becomes a row in Google Sheets, with its number, dates and amounts. What fails or doesn't add up is marked _Check by hand_ |

They use only nodes that come with n8n. You need:

- A credential for your AI model. The workflows have the OpenAI node; replace it with any other chat model.
- A _Bearer Auth_ credential with your Doconda API key from [doconda.com/app](https://doconda.com/app).
- For the email workflow, a Gmail and a Google Sheets credential.

In Doconda, each Word file costs €0.05 (`quality: "instant"` lays out the text with no AI), a recording €0.01 for every 5 minutes, and a file to read €0.01 for every 25 pages.

Tested on n8n 3.7.9, with Claude Sonnet 5.5 behind the OpenAI node. Very short notes, a recording with no speech, a wrong API key and a model that is down end with a message in the form, or with a row in the sheet. The email workflow was tested with the files sent to a webhook, without the Gmail and Google Sheets nodes.

For the Doconda node and the MCP server in n8n, see the [n8n guide](https://docs.doconda.com/agents/n8n).
