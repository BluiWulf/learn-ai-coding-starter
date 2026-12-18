import { spawn } from "node:child_process"
import { isAbsolute, resolve } from "node:path"
import { Plugin } from "@opencode/plugin"

interface SlopResult {
  stdout: string
  stderr: string
  exitCode: number | null
}

function runSlop(file: string, cwd: string, signal: AbortSignal): Promise<SlopResult> {
  return new Promise((settle, fail) => {
    const child = spawn("uv", ["run", "--no-active", "sloperator.py", file], {
      cwd,
      stdio: ["ignore", "pipe", "pipe"],
    })

    let stdout = ""
    let stderr = ""

    child.stdout.setEncoding("utf8").on("data", (chunk: string) => {
      stdout += chunk
    })
    child.stderr.setEncoding("utf8").on("data", (chunk: string) => {
      stderr += chunk
    })

    child.on("error", (error) => {
      fail(new Error(`failed to start sloperator: ${error.message}`))
    })

    child.on("close", (exitCode) => {
      signal.removeEventListener("abort", onAbort)
      settle({ stdout, stderr, exitCode })
    })

    const onAbort = () => child.kill()
    if (signal.aborted) onAbort()
    else signal.addEventListener("abort", onAbort, { once: true })
  })
}

export default Plugin.define({
  id: "run-slop",
  async setup(ctx) {
    const root = ctx.location.directory

    await ctx.tool.transform((editor) => {
      editor.add({
        name: "run_slop",
        description:
          "Run a SlopLang (.slop) file with sloperator. Returns the program's stdout, stderr, and exitCode as JSON.",
        input: {
          type: "object",
          properties: {
            path: {
              type: "string",
              description: "Path to the .slop file, relative to the project root or absolute.",
            },
          },
          required: ["path"],
          additionalProperties: false,
        },
        options: { codemode: false },
        async execute(input, context) {
          const file = isAbsolute(input.path) ? input.path : resolve(root, input.path)
          const result = await runSlop(file, root, context.signal)
          return { content: JSON.stringify(result) }
        },
      })
    })
  },
})
