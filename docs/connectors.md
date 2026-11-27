# Connectors

Signal Desk runs in Claude (claude.ai, the desktop app or Claude Code) and uses whichever of your GTM tools are connected.
On claude.ai, add them from **Settings → Connectors** (an admin may need to enable them for your organisation).
In Claude Code, add each vendor's MCP server with `claude mcp add`, using the URL from the vendor's own documentation.

| Tool | Used for | Notes |
|---|---|---|
| Salesforce or HubSpot | Import the target list and owners; optionally write a task or note | Read-only by default. Writes only with explicit approval. |
| Clay | Enrichment from 150+ providers; account research agent; Functions you enable for MCP | Uses Clay credits; admins can cap them. |
| ZoomInfo | Company, intent and news ("scoops") data | Read only. |
| Apollo | Company and contact search, enrichment | Roles only are stored by Signal Desk. |
| Web search | Company announcements, exchange notices, reputable news | Always available as the fallback. |

None of these is required: with no connectors, Signal Desk runs on web search and the files you attach.
Signal Desk never stores personal contact data, whatever a connector returns.
