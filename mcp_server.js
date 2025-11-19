import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import { z } from 'zod';
import { spawn } from 'child_process';
import { fileURLToPath } from 'url';
import { dirname, join } from 'path';
import { existsSync } from 'fs';

const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);

console.error("🚀 Zerodha Trader MCP Server Starting...");

const pythonCandidates = [
  process.env.ZERODHA_PYTHON && process.env.ZERODHA_PYTHON.trim(),
  process.platform === 'win32'
    ? join(__dirname, 'venv', 'Scripts', 'python.exe')
    : join(__dirname, 'venv', 'bin', 'python'),
  process.platform === 'win32' ? 'python' : 'python3',
  'python'
].filter(Boolean);

const pythonExecutable = pythonCandidates.find(candidate => {
  if (candidate === 'python' || candidate === 'python3') {
    return true;
  }
  return existsSync(candidate);
}) || 'python';

console.error(`🐍 Using Python executable: ${pythonExecutable}`);

const server = new McpServer({
  name: 'zerodha-trader',
  version: '1.0.0'
});

// Helper function to execute Python script
function executePythonScript(scriptPath, args) {
  return new Promise((resolve, reject) => {
    const pythonScript = join(__dirname, scriptPath);
    const pythonProcess = spawn(pythonExecutable, ['-u', pythonScript, ...args]);
    
    let stdout = '';
    let stderr = '';
    
    pythonProcess.stdout.on('data', (data) => {
      stdout += data.toString();
    });
    
    pythonProcess.stderr.on('data', (data) => {
      stderr += data.toString();
    });
    
    pythonProcess.on('close', (code) => {
      if (code !== 0) {
        reject(new Error(stderr || `Process exited with code ${code}`));
      } else {
        try {
          const result = JSON.parse(stdout.trim());
          resolve(result);
        } catch (e) {
          reject(new Error(`Failed to parse output: ${stdout}`));
        }
      }
    });
    
    pythonProcess.on('error', (error) => {
      reject(new Error(`Failed to start Python process: ${error.message}`));
    });
  });
}

// Buy Stock Tool
server.tool(
  'buy_stock',
  {
    symbol: z.string().describe('Stock symbol e.g. VIVIDHA, INFY, RELIANCE'),
    quantity: z.number().min(1).default(1).describe('Number of shares to buy')
  },
  async ({ symbol, quantity }) => {
    try {
      const result = await executePythonScript('place_order.py', [symbol, quantity.toString(), 'BUY']);
      
      if (result.success) {
        return {
          content: [
            {
              type: 'text',
              text: `✅ BUY ORDER PLACED!\n📊 Symbol: ${result.symbol}\n📈 Quantity: ${result.quantity}\n🆔 Order ID: ${result.order_id}\n👤 User: ${result.user}\n💰 Product: CNC (Delivery)\n📊 Order Type: MARKET`
            }
          ]
        };
      } else {
        return {
          content: [
            {
              type: 'text',
              text: `❌ Buy order failed: ${result.error}`
            }
          ],
          isError: true
        };
      }
    } catch (error) {
      return {
        content: [
          {
            type: 'text',
            text: `❌ Buy order failed: ${error.message}`
          }
        ],
        isError: true
      };
    }
  }
);

// Sell Stock Tool
server.tool(
  'sell_stock',
  {
    symbol: z.string().describe('Stock symbol e.g. VIVIDHA, INFY, RELIANCE'),
    quantity: z.number().min(1).default(1).describe('Number of shares to sell')
  },
  async ({ symbol, quantity }) => {
    try {
      const result = await executePythonScript('place_order.py', [symbol, quantity.toString(), 'SELL']);
      
      if (result.success) {
        return {
          content: [
            {
              type: 'text',
              text: `✅ SELL ORDER PLACED!\n📊 Symbol: ${result.symbol}\n📈 Quantity: ${result.quantity}\n🆔 Order ID: ${result.order_id}\n👤 User: ${result.user}\n💰 Product: CNC (Delivery)\n📊 Order Type: MARKET`
            }
          ]
        };
      } else {
        return {
          content: [
            {
              type: 'text',
              text: `❌ Sell order failed: ${result.error}`
            }
          ],
          isError: true
        };
      }
    } catch (error) {
      return {
        content: [
          {
            type: 'text',
            text: `❌ Sell order failed: ${error.message}`
          }
        ],
        isError: true
      };
    }
  }
);

// Get Stock Price Tool
server.tool(
  'get_stock_price',
  {
    symbol: z.string().describe('Stock symbol to get current price')
  },
  async ({ symbol }) => {
    try {
      // Mock price for now
      const mockPrice = (Math.random() * 1000 + 10).toFixed(2);
      return {
        content: [
          {
            type: 'text',
            text: `📊 ${symbol}: ₹${mockPrice} (mock data)`
          }
        ]
      };
    } catch (error) {
      return {
        content: [
          {
            type: 'text',
            text: `❌ Failed to get price: ${error.message}`
          }
        ],
        isError: true
      };
    }
  }
);

console.error("✅ Tools registered: buy_stock, sell_stock, get_stock_price");
console.error("🔍 Tool details:");
console.error("   - buy_stock: registered");
console.error("   - sell_stock: registered");
console.error("   - get_stock_price: registered");

// Start the server
async function main() {
  try {
    const transport = new StdioServerTransport();
    await server.connect(transport);
    console.error('🎯 Zerodha Trader MCP Server Ready!');
    console.error('💡 Tools available: buy_stock, sell_stock, get_stock_price');
  } catch (error) {
    console.error('❌ Server error:', error);
    process.exit(1);
  }
}

main();