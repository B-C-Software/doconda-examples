# Next.js chatbot that delivers documents

A chatbot with the [Vercel AI SDK](https://ai-sdk.dev) that creates Word, Excel, PowerPoint and PDF files, edits the ones the user attaches and reads any other: scans, photos, audio and video. No sandbox and no document libraries: the tools come from [`@doconda/ai-sdk`](https://www.npmjs.com/package/@doconda/ai-sdk).

```bash
cp .env.example .env.local   # your Doconda and Vercel AI Gateway keys
npm install
npm run dev
```

- `app/api/chat/route.ts` gives the tools to the model. Change `MODEL` for any other: Doconda works with all of them.
- `app/api/files/route.ts` uploads what the user attaches and returns its `file_id`.
- If your app sends the files inside the messages instead, wrap the model with [`docondaFiles()`](https://docs.doconda.com/guides/adapter): one line, and any model reads them.
- `app/page.tsx` shows the answer and a download button for each file.

Before you publish it, put your own sign-in and a limit per user in front of both routes: whoever can call them spends your balance.
