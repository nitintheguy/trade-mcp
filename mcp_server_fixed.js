import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import { z } from 'zod';

const server = new McpServer({
  name: 'zerodha-trader',
  version: '1.0.0'
});

// Buy Stock Tool
server.registerTool('buy_stock', {
  description: 'Buy stocks on Zerodha',
  inputSchema: {
    symbol: z.string().describe('Stock symbol e.g. VIVIDHA, INFY, RELIANCE'),
    quantity: z.number().min(1).default(1).describe('Number of shares to buy')
  }
}, async ({ symbol, quantity }) => {
  return {
    content: [{
      type: 'text',
      text: `BUY ORDER: ${quantity} shares of ${symbol}\nStatus: Would execute at market price\nProduct: CNC (Delivery)`
    }]
  };
});

// Sell Stock Tool
server.registerTool('sell_stock', {
  description: 'Sell stocks on Zerodha',
  inputSchema: {
    symbol: z.string().describe('Stock symbol e.g. VIVIDHA, INFY, RELIANCE'),
    quantity: z.number().min(1).default(1).describe('Number of shares to sell')
  }
}, async ({ symbol, quantity }) => {
  return {
    content: [{
      type: 'text',
      text: `SELL ORDER: ${quantity} shares of ${symbol}\nStatus: Would execute at market price\nProduct: CNC (Delivery)`
    }]
  };
});

// Get Stock Price Tool
server.registerTool('get_stock_price', {
  description: 'Get current stock price from Zerodha',
  inputSchema: {
    symbol: z.string().describe('Stock symbol to get current price')
  }
}, async ({ symbol }) => {
  const mockPrice = (Math.random() * 1000 + 10).toFixed(2);
  return {
    content: [{
      type: 'text',
      text: `${symbol}: Rs ${mockPrice} (mock data)`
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







