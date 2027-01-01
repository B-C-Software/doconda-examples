import { Doconda, DocondaError } from "@doconda/ai-sdk"

// ===== Main =====

export async function POST(request: Request) {
  const file = (await request.formData()).get("file")
  if (!(file instanceof File)) return Response.json({ error: "Send a file." }, { status: 400 })
  try {
    const { id, filename } = await new Doconda().files.upload(file, file.name)
    return Response.json({ id, filename })
  } catch (error) {
    if (error instanceof DocondaError) return Response.json({ error: error.message }, { status: error.status })
    throw error
  }
}
