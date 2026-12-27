# CheckDomainRating.com MCP server

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-check-domain-rating-mcp-server-12dbf882/badge.svg)](https://www.tensorblock.co/mcp/servers/github-check-domain-rating-mcp-server-12dbf882)

Checking how strong a website is, one site at a time, is slow. Connect your AI assistant to CheckDomainRating.com and ask for the rating of any domain in plain words. Up to 100 domains are looked up in one go, without leaving the conversation.

The rating is an independent 0 to 100 logarithmic rating based on the number and authority of unique linking domains, computed from our own web-scale link index, refreshed monthly.

This is a hosted server. There is nothing to install or run.

**Server address:** `https://checkdomainrating.com/mcp`

## How to add it

1. In your assistant's settings, add a new MCP server (some apps call it a connector or an integration) and paste in the server address above.
2. Your assistant opens a page on checkdomainrating.com. Sign in, or open a free account with your email address, then choose Approve.
3. Start a new conversation and ask something, for example: "What is the rating of example.com, and how does it compare with example.org?"

Sign-in uses OAuth. Your API key is not used here and is never shared with the assistant.

### Claude Code

```sh
claude mcp add --transport http checkdomainrating https://checkdomainrating.com/mcp
```

### Cursor, and other apps that keep their servers in a settings file

```json
{
  "mcpServers": {
    "checkdomainrating": { "url": "https://checkdomainrating.com/mcp" }
  }
}
```

### VS Code

```json
{
  "servers": {
    "checkdomainrating": { "type": "http", "url": "https://checkdomainrating.com/mcp" }
  }
}
```

Any other app that can connect to an MCP server over HTTP works the same way: give it the server address and sign in when it asks.

## Tools

| Tool | What it does |
| --- | --- |
| `check_domain_ratings` | The rating of up to 100 domains in one call, each from 0 to 100. A domain nobody links to returns 0. An entry that cannot be read as a domain returns null. |
| `list_data_downloads` | A download link for every monthly data file, newest first. Needs the bulk data licence. |

Both tools only read. They never change your account.

## Limits and price

- A free account gets 25 calls a day, up to 100 domains each. No card needed.
- The monthly plan lifts the daily limit.
- The MCP server and the data API share one daily allowance.

See [checkdomainrating.com](https://checkdomainrating.com) for plans.

## Privacy

We look up the rating and then the domain is gone. There is no history and no record of what you asked about against your account. See the [privacy policy](https://checkdomainrating.com/en/privacy-policy).

## Support

Email hello@checkdomainrating.com.

## About this repository

This repository holds the listing for the [official MCP registry](https://registry.modelcontextprotocol.io) (`server.json`) and this guide. The server itself runs at checkdomainrating.com.

CheckDomainRating.com is operated by Two Phase, LLC. MIT licence.
