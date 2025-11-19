import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import { z } from 'zod';

console.error('Test MCP Server Starting...');

const server = new McpServer({
  name: 'test-server',
  version: '1.0.0'
});

server.registerTool('test_tool', {
  description: 'A simple test tool',
  inputSchema: {
    message: z.string().describe('Test message')
  }
}, async ({ message }) => {
  return {
    content: [{
      type: 'text',
      text: `Test response: ${message}`
    }]
  };
});

async function main() {
  try {
    const transport = new StdioServerTransport();
    await server.connect(transport);
    console.error('Test MCP Server Ready!');
  } catch (error) {
    console.error('Server error:', error);
    process.exit(1);
  }
}

main();








