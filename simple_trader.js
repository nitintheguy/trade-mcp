import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import { z } from 'zod';

console.error("🔧 Starting Simple Trader MCP Server...");

const server = new McpServer({
  name: 'simple-trader',
  version: '1.0.0'
});

// Simple test tool
server.tool(
  'hello',
  {
    name: z.string().optional()
  },
  async ({ name }) => {
    return {
      content: [
        {
          type: 'text',
          text: `Hello ${name || 'there'}! Simple trader is working! 🎉`
        }
      ]
    };
  }
);

// Buy tool
server.tool(
  'buy',
  {
    stock: z.string(),
    quantity: z.number().default(1)
  },
  async ({ stock, quantity }) => {
    return {
      content: [
        {
          type: 'text',
          text: `✅ Would buy ${quantity} shares of ${stock}`
        }
      ]
    };
  }
);

async function main() {
  const transport = new StdioServerTransport();
  await server.connect(transport);
  console.error('✅ Simple Trader MCP server ready!');
}

main().catch((error) => {
  console.error('❌ Server error:', error);
  process.exit(1);
});