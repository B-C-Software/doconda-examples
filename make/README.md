# Make scenarios

In a new scenario, open the **⋮** menu, choose **Import blueprint** and select the file.

| Blueprint | What it does |
| - | - |
| [`notes-to-word-report.json`](notes-to-word-report.json) | Takes a title and rough notes, writes the report with Make's own AI, and returns it as an editable Word file |

After you import it:

1. Open **Write the report** and choose **Save**. It uses Make's AI Provider, which spends your Make credits.
2. Open **Make the Word file**, choose **Create a connection**, and set **API key** to `Bearer` followed by a space and your Doconda API key from [doconda.com/app](https://doconda.com/app), and **Allowed service origins** to `https://api.eu.doconda.com`.
3. Choose **Run once**. The file is in the output of **Download the file**: add Gmail, Google Drive or any other module after it.

Each report costs €0.05 in Doconda: `quality: "instant"` lays out the text with no AI.

For every step and what to do when something fails, see the [Make guide](https://docs.doconda.com/agents/make).
