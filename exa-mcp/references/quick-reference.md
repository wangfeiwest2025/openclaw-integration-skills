# Exa MCP - Quick Reference

## Core Tools (Use First)

| Tool | Purpose | When to Use |
|------|---------|-------------|
| `web_search_exa` | General web search | Any general topic, news, articles |
| `get_code_context_exa` | Code examples & docs | Code snippets, API docs, tutorials |
| `company_research_exa` | Company information | Business info, news, products |

## Advanced Tools (Specific Needs)

| Tool | Purpose | When to Use |
|------|---------|-------------|
| `web_search_advanced_exa` | Advanced search | Filters, domains, dates, specific control |
| `crawling_exa` | Extract URL content | Known URL, need full page content |
| `people_search_exa` | Find professionals | LinkedIn, experts, professional profiles |
| `deep_researcher_start` | Start research | Complex topics, comprehensive report |
| `deep_researcher_check` | Check research | Monitor deep research progress |

## Decision Tree

```
Need information?
│
├─ Learn how to implement code?
│  └─ get_code_context_exa
│
├─ Research a company?
│  └─ company_research_exa
│
├─ Find a person/expert?
│  └─ people_search_exa
│
├─ Complex topic requiring detailed report?
│  └─ deep_researcher_start → check with deep_researcher_check
│
├─ Have a specific URL?
│  └─ crawling_exa
│
├─ Need filters/domains/dates?
│  └─ web_search_advanced_exa
│
└─ General search (default)
   └─ web_search_exa
```

## Common Query Patterns

### Code Search
```
Query: "[language] [topic] example"
Example: "Python OAuth implementation"
Example: "React hooks useEffect patterns"
```

### Company Research
```
Query: "[company name]"
Example: "OpenAI"
Example: "Anthropic"
```

### People Search
```
Query: "[skill/topic] experts"
Example: "machine learning researchers"
Example: "AI ethics experts"
```

### General Web Search
```
Query: "[topic] [context]"
Example: "latest news about quantum computing"
Example: "best practices for API design"
```

### Deep Research
```
Query: "[comprehensive topic description]"
Example: "detailed report on renewable energy adoption in Europe"
```

## Rate Limit Handling

**Symptom:** Rate limit error (429)

**Solution:** Add your API key
```
https://mcp.exa.ai/mcp?exaApiKey=YOUR_EXA_KEY
```

Get key: https://dashboard.exa.ai/api-keys

## MCP Configuration

**URL:**
```
https://mcp.exa.ai/mcp
```

**Full configuration (all tools):**
```
https://mcp.exa.ai/mcp?tools=web_search_exa,web_search_advanced_exa,get_code_context_exa,crawling_exa,company_research_exa,people_search_exa,deep_researcher_start,deep_researcher_check
```

## Typical Workflow

1. **Identify the information need**
2. **Choose the appropriate tool** (use decision tree)
3. **Formulate a clear query**
4. **Execute and analyze results**
5. **Follow up if needed:**
   - Use `crawling_exa` for specific URLs
   - Use `deep_researcher_start` for complex topics
   - Use `web_search_advanced_exa` for refinement

## Tips

- **Be specific** in your queries for better results
- **Start simple** with core tools before advanced ones
- **Deep research takes time** - monitor with `deep_researcher_check`
- **Use crawling for known URLs** - not for discovery
- **Advanced search** gives more control - use when you know what you want

## Links

- **Documentation:** https://exa.ai/docs/reference/exa-mcp.md
- **GitHub:** https://github.com/exa-labs/exa-mcp-server
- **API Keys:** https://dashboard.exa.ai/api-keys
- **Dashboard:** https://dashboard.exa.ai
