// EnergyAI over MCP in ~25 lines (Node 18+). No key needed to start.
//   npm install @modelcontextprotocol/sdk && node index.mjs 05401
// Connects to the hosted Streamable HTTP server, lists the tools and asks for incentive guidance.
import { Client } from '@modelcontextprotocol/sdk/client/index.js';
import { StreamableHTTPClientTransport } from '@modelcontextprotocol/sdk/client/streamableHttp.js';

const zip = process.argv[2] ?? '05401';
const headers = { 'user-agent': process.env.ENERGYAI_UA ?? 'energyai-example-mcp-quickstart/1' };
if (process.env.ENERGYAI_KEY) headers.authorization = `Bearer ${process.env.ENERGYAI_KEY}`; // free key: 100 informational calls/day

const client = new Client({ name: 'energyai-mcp-quickstart', version: '1.0.0' });
await client.connect(new StreamableHTTPClientTransport(new URL('https://api.energyaisolution.com/mcp'), { requestInit: { headers } }));

const { tools } = await client.listTools();
console.log(`${tools.length} tools, e.g. ${tools.slice(0, 5).map(t => t.name).join(', ')}`);

const result = await client.callTool({ name: 'check_incentives', arguments: { zipCode: zip } });
const data = JSON.parse(result.content.find(c => c.type === 'text')?.text ?? '{}');
console.log(`Incentive guidance for ${zip}:`);
for (const line of (data.incentives ?? []).slice(0, 4)) console.log(`- ${line}`);
await client.close();
