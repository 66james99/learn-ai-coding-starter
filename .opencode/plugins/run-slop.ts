import { spawn } from "node:child_process"
import { isAbsolute, resolve } from "node:path"

import { Plugin } from "@opencode/plugin"

const TIMEOUT_MS = 30_000

interface RunResult {
  stdout: string
  stderr: string
  exitCode: number
}

export default Plugin.define({
  id: "run-slop",
  async setup(ctx) {
    // Sloperator is run from the project root so `uv` finds pyproject.toml.
    const root = ctx.location.directory

    const run = (script: string) =>
      new Promise<RunResult>((done) => {
        let result: RunResult | undefined

        const settle = (value: RunResult) => {
          if (result !== undefined) return
          result = value
          done(value)
        }

        const child = spawn("uv", ["run", "--no-active", "sloperator.py", script], {
          cwd: root,
          stdio: ["ignore", "pipe", "pipe"],
        })

        let stdout = ""
        let stderr = ""
        let timedOut = false

        const timer = setTimeout(() => {
          timedOut = true
          child.kill("SIGKILL")
        }, TIMEOUT_MS)

        child.stdout?.setEncoding("utf8").on("data", (chunk: string) => {
          stdout += chunk
        })
        child.stderr?.setEncoding("utf8").on("data", (chunk: string) => {
          stderr += chunk
        })

        child.on("error", (error) => {
          clearTimeout(timer)
          settle({ stdout, stderr: `${stderr}${error.message}\n`, exitCode: 127 })
        })

        child.on("close", (code) => {
          clearTimeout(timer)
          if (timedOut) {
            settle({ stdout, stderr: `${stderr}timed out after ${TIMEOUT_MS}ms\n`, exitCode: 124 })
            return
          }
          settle({ stdout, stderr, exitCode: code ?? 1 })
        })
      })

    await ctx.tool.transform((editor) => {
      editor.add({
        name: "run_slop",
        // Expose run_slop directly instead of only through the Code Mode `execute` tool.
        options: { codemode: false },
        description:
          "Run a SlopLang (.slop) program with Sloperator. " +
          "Returns a JSON object with stdout, stderr, and exitCode. " +
          "Programs are killed after 30 seconds.",
        input: {
          type: "object",
          properties: {
            path: {
              type: "string",
              description: "Path to the .slop file. Relative paths resolve from the project root.",
            },
          },
          required: ["path"],
          additionalProperties: false,
        },
        execute: async (input) => {
          const { path } = input as { path: string }
          const script = isAbsolute(path) ? path : resolve(root, path)
          return { content: JSON.stringify(await run(script)) }
        },
      })
    })

    await ctx.tool.transform((editor) => {
      editor.update("run_slop", (tool) => {
        tool.description +=
          " Use this tool to run individual .slop examples when checking language behavior. Use the test suite for regression testing."
      })
    })
  },
})
