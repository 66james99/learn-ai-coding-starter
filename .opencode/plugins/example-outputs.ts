import { spawn } from "node:child_process"
import { readdir } from "node:fs/promises"
import { join } from "node:path"

import { Plugin } from "@opencode/plugin"

interface ExampleResult {
  name: string
  exitCode: number
  firstLine: string
}

export default Plugin.define({
  id: "example-outputs",
  async setup(ctx) {
    const root = ctx.location.directory
    const examplesDir = join(root, "examples")

    const run = (file: string) =>
      new Promise<{ exitCode: number; firstLine: string }>((done) => {
        const child = spawn("uv", ["run", "--no-active", "sloperator.py", file], {
          cwd: root,
          stdio: ["ignore", "pipe", "pipe"],
        })

        let stdout = ""
        let settled = false
        const settle = (value: { exitCode: number; firstLine: string }) => {
          if (settled) return
          settled = true
          done(value)
        }

        child.stdout?.setEncoding("utf8").on("data", (chunk: string) => {
          stdout += chunk
        })

        child.on("error", () => {
          settle({ exitCode: 127, firstLine: "" })
        })

        child.on("close", (code) => {
          settle({ exitCode: code ?? 1, firstLine: stdout.split("\n")[0] ?? "" })
        })
      })

    await ctx.tool.transform((editor) => {
      editor.add({
        name: "example_outputs",
        options: { codemode: false },
        description:
          "Run every examples/*.slop file and report the filename, exit code, and first output line.",
        input: {
          type: "object",
          properties: {},
          additionalProperties: false,
        },
        execute: async () => {
          const names = (await readdir(examplesDir))
            .filter((name) => name.endsWith(".slop"))
            .sort()
          const examples: ExampleResult[] = []

          for (const name of names) {
            const result = await run(join(examplesDir, name))
            examples.push({ name, ...result })
          }

          return { content: JSON.stringify({ examples }) }
        },
      })
    })
  },
})
