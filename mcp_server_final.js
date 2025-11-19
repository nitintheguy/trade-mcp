import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import { z } from 'zod';

const server = new McpServer({
  name: 'zerodha-trader',
  version: '1.0.0'
});

server.registerTool('buy_stock', {
  description: 'Buy stocks on Zerodha',
  inputSchema: {
    symbol: z.string().describe('Stock symbol'),
    quantity: z.number().min(1).default(1).describe('Number of shares')
  }
}, async ({ symbol, quantity = 1 }) => {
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
}, async ({ symbol, quantity = 1 }) => {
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

async function main() {
  const transport = new StdioServerTransport();
  await server.connect(transport);
}

main().catch(error => {
  console.error('Server error:', error);
  process.exit(1);
});

