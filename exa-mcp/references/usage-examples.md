# Exa MCP - Usage Examples

## Example 1: Finding Code Snippets

**User Request:**
```
Show me how to implement OAuth 2.0 with refresh tokens in Python
```

**Tool to Use:**
- `get_code_context_exa`

**Query:**
```
OAuth 2.0 refresh token implementation Python
```

**Alternative Approach (if code not found):**
1. Use `web_search_exa` with query "OAuth 2.0 Python tutorial"
2. Extract specific URL with `crawling_exa`

---

## Example 2: Company Competitive Analysis

**User Request:**
```
Compare Stripe and PayPal's pricing models and recent features
```

**Tools to Use:**
- `company_research_exa` for Stripe
- `company_research_exa` for PayPal

**Queries:**
```
Stripe pricing models features
PayPal pricing models features
```

**Alternative Approach (for deeper analysis):**
- Use `web_search_advanced_exa` with domain filtering:
  - Include domains: stripe.com, paypal.com
  - Exclude URLs with "/blog" if comparing only product pricing

---

## Example 3: Finding Experts

**User Request:**
```
Find AI researchers specializing in reinforcement learning at top universities
```

**Tool to Use:**
- `people_search_exa`

**Query:**
```
reinforcement learning researchers universities
```

**Follow-up:**
- Use `web_search_exa` to verify profiles and recent publications
- Use `crawling_exa` to extract research papers or LinkedIn profiles

---

## Example 4: Deep Research Project

**User Request:**
```
Create a comprehensive report on the state of quantum computing startups in 2026
```

**Tools to Use:**
- `deep_researcher_start` to initiate research
- `deep_researcher_check` to monitor progress

**Initial Query:**
```
Comprehensive report on quantum computing startups in 2026, including funding rounds, key players, technical breakthroughs, and market outlook
```

**Monitoring Flow:**
```
1. deep_researcher_start with query
2. Wait (may take several minutes)
3. deep_researcher_check to get status
4. Repeat step 3 until status shows "complete"
5. Retrieve final report
```

**Expected Output:**
- Detailed markdown report with citations
- Structured sections covering research scope
- Links to all source materials

---

## Example 5: Technical Documentation Search

**User Request:**
```
Find the latest documentation for React Server Components
```

**Tool to Use:**
- `get_code_context_exa` (for code examples)
- `web_search_exa` (for official docs)

**Queries:**
```
React Server Components documentation
React Server Components examples
```

**Strategy:**
1. Use `web_search_exa` to find official React documentation
2. Use `get_code_context_exa` to find working code examples
3. Use `crawling_exa` to extract full documentation pages

---

## Example 6: News Monitoring

**User Request:**
```
What are the latest developments in AI agents and autonomous systems?
```

**Tool to Use:**
- `web_search_exa` with freshness emphasis

**Query:**
```
latest developments AI agents autonomous systems news 2026
```

**Alternative (if using `web_search_advanced_exa`):**
- Set `maxAgeHours: 48` (for last 48 hours)
- Set `category: "news"`
- Limit `numResults: 10`

---

## Example 7: Extracting Content from Specific URLs

**User Request:**
```
Summarize this article: https://blog.example.com/how-to-build-llm-apps
```

**Tool to Use:**
- `crawling_exa`

**URL:**
```
https://blog.example.com/how-to-build-llm-apps
```

**Expected Output:**
- Full article content in markdown format
- Clean, readable text
- Metadata (title, author, publish date if available)

**Note:** `crawling_exa` is for known URLs. Use `web_search_exa` for discovery.

---

## Example 8: API Documentation Research

**User Request:**
```
I need to understand how to use the OpenAI API for function calling
```

**Tools to Use:**
- `get_code_context_exa` (for code examples)
- `web_search_exa` (for official docs)
- `crawling_exa` (to extract full documentation)

**Queries:**
```
OpenAI API function calling examples
OpenAI function calling documentation
```

**Strategy:**
1. Use `web_search_exa` to find official OpenAI documentation
2. Use `get_code_context_exa` to find community examples
3. Use `crawling_exa` to extract specific documentation pages
4. Synthesize information into clear usage guide

---

## Example 9: Academic Research Support

**User Request:**
```
Find recent papers on transformer architecture improvements
```

**Tool to Use:**
- `web_search_exa` or `web_search_advanced_exa`

**Query:**
```
transformer architecture improvements papers 2025 2026
```

**Advanced Options (with `web_search_advanced_exa`):**
- Include domains: arxiv.org, openreview.net
- Set `maxAgeHours: 8760` (last year)

**Follow-up:**
- Use `deep_researcher_start` for comprehensive literature review
- Use `crawling_exa` to extract abstracts and full papers

---

## Example 10: Product Research with Comparison

**User Request:**
```
Compare the best database options for handling high-throughput time-series data
```

**Tool to Use:**
- `web_search_exa` for comparisons
- `web_search_advanced_exa` for detailed research

**Queries:**
```
best databases high-throughput time-series data comparison
time-series databases benchmark performance
```

**Advanced Search Strategy:**
1. Use `web_search_exa` for general comparison articles
2. Use `web_search_advanced_exa` with specific filters:
   - Include domains: timescale.com, influxdata.com, clickhouse.com
   - Target technical content and benchmarks
3. Look for performance benchmarks, pricing, and scalability comparisons
4. Synthesize into structured comparison table

---

## Example 11: Finding Open Source Projects

**User Request:**
```
Find active open source projects for building AI agents
```

**Tool to Use:**
- `get_code_context_exa` (for repositories)
- `web_search_exa` (for directories and lists)

**Queries:**
```
active open source AI agents frameworks libraries
AI agent projects GitHub
```

**Follow-up:**
- Use `company_research_exa` to research companies backing these projects
- Check GitHub stars and recent activity (if available in results)

---

## Example 12: Troubleshooting and Debugging

**User Request:**
```
Getting a CORS error when making API calls from frontend. How do I fix this?
```

**Tool to Use:**
- `web_search_exa` (for solutions)
- `get_code_context_exa` (for code examples)

**Queries:**
```
fix CORS error frontend API call
CORS troubleshooting example code
```

**Strategy:**
1. Search for common CORS solutions
2. Find code examples showing proper setup
3. Extract specific URL with `crawling_exa` if documentation needed
4. Provide step-by-step solution with code snippets
