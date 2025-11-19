import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import { z } from 'zod';

// Log to stderr (MCP protocol uses stdout for messages, stderr for logs)
const log = (...args) => {
  console.error('[MCP Server]', ...args);
};

log('Starting server...');

process.on('uncaughtException', (error) => {
  log('Uncaught exception:', error);
  process.exit(1);
});

process.on('unhandledRejection', (reason, promise) => {
  log('Unhandled rejection:', reason);
  process.exit(1);
});

try {
  const server = new McpServer({
    name: 'zerodha-trader',
    version: '1.0.0'
  });

  log('Server instance created');

  server.registerTool('buy_stock', {
    description: 'Buy stocks on Zerodha',
    inputSchema: {
      symbol: z.string().describe('Stock symbol'),
      quantity: z.number().min(1).default(1).describe('Number of shares')
    }
  }, async ({ symbol, quantity }) => {
    return {
      content: [{
        type: 'text',
        text: `BUY: ${quantity} shares of ${symbol}`
      }]
    };
  });

  server.registerTool('sell_stock', {
    description: 'Sell stocks on Zerodha',
    inputSchema: {
      symbol: z.string().describe('Stock symbol'),
      quantity: z.number().min(1).default(1).describe('Number of shares')
    }
  }, async ({ symbol, quantity }) => {
    return {
      content: [{
        type: 'text',
        text: `SELL: ${quantity} shares of ${symbol}`
      }]
    };
  });

  server.registerTool('get_stock_price', {
    description: 'Get stock price',
    inputSchema: {
      symbol: z.string().describe('Stock symbol')
    }
  }, async ({ symbol }) => {
    return {
      content: [{
        type: 'text',
        text: `${symbol}: Rs 100.00`
      }]
    };
  });

  log('Tools registered');

  async function main() {
    try {
      log('Creating transport...');
      const transport = new StdioServerTransport();
      log('Connecting to transport...');
      await server.connect(transport);
      log('Connected successfully, waiting for messages...');
    } catch (error) {
      log('Connection error:', error);
      process.exit(1);
    }
  }

  main().catch((error) => {
    log('Main error:', error);
    process.exit(1);
  });
} catch (error) {
  log('Initialization error:', error);
  process.exit(1);
}
