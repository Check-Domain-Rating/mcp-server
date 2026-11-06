# Installing the CheckDomainRating.com MCP server

This is a hosted server. Nothing needs to be downloaded, built or run.

1. Add a remote MCP server named `checkdomainrating` with the address `https://checkdomainrating.com/mcp` and the Streamable HTTP transport. For a settings file:

   ```json
   {
     "mcpServers": {
       "checkdomainrating": {
         "type": "streamableHttp",
         "url": "https://checkdomainrating.com/mcp"
       }
     }
   }
   ```

2. No API key or environment variable is needed. The first time the server is used, it asks the person to sign in through OAuth in their browser. They sign in, or open a free account with their email address, and choose Approve.

3. Test it by calling `check_domain_ratings` with `{"domains": ["example.com"]}`. The result lists each domain with its rating from 0 to 100.

A free account gets 25 calls a day, with up to 100 domains in each call.
