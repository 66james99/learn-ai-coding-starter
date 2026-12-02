import { appendFile, mkdir } from "node:fs/promises"
import { join } from "node:path"

import { Plugin } from "@opencode/plugin"

const LOGGED_TOOLS = new Set(["edit", "write", "patch"])

export default Plugin.define({
  id: "edit-log",
  async setup(ctx) {
    const logs = join(ctx.location.directory, "logs")
    const logPath = join(logs, "plugin-tools.log")

    await ctx.tool.hook("execute.after", async (event) => {
      if (event.status !== "completed" || !LOGGED_TOOLS.has(event.tool)) return

      await mkdir(logs, { recursive: true })
      await appendFile(
        logPath,
        `${JSON.stringify({ tool: event.tool, status: event.status })}\n`,
        "utf8",
      )
    })
  },
})
