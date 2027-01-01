# Make scenarios

In a new scenario, open the **⋮** menu, choose **Import blueprint** and select the file.

| Blueprint | What it does |
| - | - |
| [`notes-to-word-report.json`](notes-to-word-report.json) | Takes a title and rough notes, writes the report with Make's own AI, and returns it as an editable Word file |
| [`recording-to-word-minutes.json`](recording-to-word-minutes.json) | Turns each recording in a Google Drive folder into meeting minutes in Word, in another folder |
| [`email-files-to-google-sheets.json`](email-files-to-google-sheets.json) | Turns each file sent to an email address (PDF, scan, photo, Word or Excel) into a row in Google Sheets |

## Notes to a Word report

1. Open **Write the report** and choose **Save**. It uses Make's AI Provider, which spends your Make credits.
2. Open **Make the Word file**, choose **Create a connection**, and set **API key** to `Bearer` followed by a space and your Doconda API key from [doconda.com/app](https://doconda.com/app), and **Allowed service origins** to `https://api.eu.doconda.com`.
3. Choose **Run once**. The file is in the output of **Download the file**: add Gmail, Google Drive or any other module after it.

Each report costs €0.05 in Doconda: `quality: "instant"` lays out the text with no AI.

## Recording to Word minutes

1. In **New recording**, connect Google Drive and choose the folder where you leave the recordings. Connect it in **Get the recording** too.
2. In **Save the minutes** and **Say why not**, choose a different folder for the results: with the same one, the scenario would read its own files.
3. In **Send it to Doconda**, **Check again** and **Make the Word file**, choose the Doconda connection (step 2 above).
4. Open **Write the minutes** and choose **Save**.

Doconda writes down what is said, and Make's own AI turns it into a summary, the decisions, the actions and the open questions. If nobody speaks in the recording, you get a text file that says so. Make sure the people recorded agreed to it.

It costs €0.01 for every 5 minutes of recording plus €0.05 per Word file. Make's free plan stops a scenario after 5 minutes and takes files of up to 5 MB: enough for recordings of about 5 minutes. On the paid plans, the scenario waits for up to 30 minutes: recordings of about 40.

## Email files to Google Sheets

1. Create a spreadsheet with this first row: `Received`, `From`, `File`, `Type`, `Number`, `Issuer`, `Customer`, `Date`, `Due date`, `Currency`, `Net`, `Tax`, `Total`, `Status`. In **File** → **Settings**, use a locale with a decimal point, such as United States.
2. Open **New email with files** and create the address. Forward your files to it, by hand or with a rule in your email. Keep the address private: anyone who has it can add rows.
3. In **Read the file**, choose the Doconda connection. Open **Take out the data** and choose **Save**.
4. In **Add the row** and **Add a row to check**, connect Google Sheets and paste the ID of the spreadsheet (it is in its URL) and the name of the sheet.
5. Choose **Immediately as data arrives** in the schedule and turn the scenario on.

`Status` says `OK` when net plus tax gives the total. If the sums don't match, or a file can't be read, it says `Check by hand` and why. Logos and signatures are left out. It costs €0.01 for every 25 pages.

For every step and what to do when something fails, see the [Make guide](https://docs.doconda.com/agents/make).
