# OpenClaw Integration Skills

Integration skills for OpenClaw - MCP servers, API bridges, and service adapters.

## Skills

### iflow2api
iFlow CLI to OpenAI API bridge. Converts iFlow CLI AI services (glm-5, kimi, qwen, etc.) into OpenAI-compatible endpoints.

**Features:**
- 12 models available via OpenAI API format
- Long context support (256K tokens)
- Multimodal capabilities (qwen-vl-max)
- Management UI included

**Setup:**
```bash
# Clone this repository
git clone https://github.com/wangfeiwest2025/openclaw-integration-skills.git
cd openclaw-integration-skills/iflow2api

# Follow SKILL.md for detailed setup instructions
```

### xiaohongshu-mcp
Xiaohongshu (RedNote) MCP server integration for content publishing and interaction.

**Features:**
- Publish notes (image, text, video)
- Search content and trends
- Analyze post details and comments

**Prerequisites:**
- xiaohongshu-mcp-darwin-amd64 binary
- QR code login via xiaohongshu-login-darwin-amd64

### tweetclaw
TweetClaw OpenClaw plugin for structured X/Twitter automation through Xquik.

**Features:**
- Search tweets and search tweet replies
- Monitor tweets and deliver webhooks
- Follower export and user lookup
- Media upload and media download
- Reviewed post tweets, post tweet replies, direct messages, and giveaway draws

**Setup:**
```bash
openclaw plugins install @xquik/tweetclaw
openclaw config set tools.alsoAllow '["explore", "tweetclaw"]'
```

Use the [GitHub repo](https://github.com/Xquik-dev/tweetclaw) for source and the [ClawHub listing](https://clawhub.ai/plugins/@xquik/tweetclaw) for discovery. npm remains the install source.

### tavily-search
AI-optimized web search via Tavily API.

**Features:**
- Fast, relevance-scored search results
- AI-generated summaries
- News search with time range filtering

**Setup:**
```bash
# Set API key
export TAVILY_API_KEY="your_api_key"

# Or add to config file
echo "TAVILY_API_KEY=tvly-..." >> ~/.config/tavily/config
```

### exa-mcp
Exa AI-powered search tools via MCP integration.

**Features:**
- Semantic web search
- Code context search
- Company and people research
- Deep research workflows

**Configuration:**
MCP server running on localhost with Exa API key configured.

### edge-tts
Microsoft Edge TTS (Text-to-Speech) integration.

**Features:**
- Multiple voices and languages
- Speed and pitch adjustment
- Subtitle generation support
- High-quality audio output

## Installation

Each skill has its own `SKILL.md` with detailed installation and usage instructions.

To use a skill in OpenClaw:

1. Copy the skill directory to `~/.openclaw/workspace/skills/`
2. Read the skill's `SKILL.md` for setup
3. Configure any required API keys or binaries
4. Restart OpenClaw or reload the skill

## Available Scripts

- `start-iflow2api.sh` - Start iflow2api service
- `stop-iflow2api.sh` - Stop iflow2api service
- `status-iflow2api.sh` - Check iflow2api service status

## Contributing

Pull requests are welcome! For major changes, please open an issue first.

## License

MIT License - See LICENSE file for details

## Author

**Wang Fei** (wangfeiwest2025)

## Acknowledgments

- OpenClaw community
- iFlow CLI team
- Tavily API
- Exa
- Microsoft Edge TTS
