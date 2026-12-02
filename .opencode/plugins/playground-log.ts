import { appendFile, mkdir } from "node:fs/promises"
import { join } from "node:path"

import { Plugin } from "@opencode/plugin"

export default Plugin.define({
  id: "playground-log",
  async setup(ctx) {
    const logs = join(ctx.location.directory, "logs")
    const logPath = join(logs, "plugin-playground.log")

    await ctx.tool.hook("execute.before", async (event) => {
      if (event.tool !== "shell") return

      const input = event.input as { command?: unknown }
      if (typeof input?.command !== "string" || !input.command.includes("playground/server.py")) {
        return
      }

      await mkdir(logs, { recursive: true })
      await appendFile(logPath, "playground shell request\n", "utf8")
    })
  },
})
