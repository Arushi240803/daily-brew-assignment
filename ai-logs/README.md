# ai-logs

Put your REAL AI session logs here. Do not write them yourself and do not edit them.

## How to save them
- **Claude Code:** inside a session type `/export`. It saves the conversation as a text file (or copies it).
  Move the file into this folder, e.g. `ai-logs/claude-code-session-1.txt`. Do this for every session.
- **Claude.ai chat (this project was planned and built in a chat):** open the conversation, select all the
  messages, copy, and paste into a new file such as `ai-logs/claude-chat-part-a-and-b.md`.
  Add a first line saying it is a claude.ai chat transcript. If the chat has an export/share option, you can use that instead.
- **Cursor / Codex / other:** export the session history or copy-paste it. Raw is fine.

PowerShell example to create the file after you copy the text:
```powershell
Get-Clipboard | Set-Content -Encoding UTF8 ai-logs\claude-chat.md
```
Check that no API key appears in the logs before you push them.
