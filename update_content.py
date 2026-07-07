import json

# Read old content
with open('/Users/swastik/portfolio/my-portfolio/refference only/oldportfolio/portfolio-main/src/data/content.json', 'r') as f:
    old_data = json.load(f)

# Get the two projects
ai_portfolio = next((p for p in old_data['projects'] if p['slug'] == 'ai-portfolio-intelligence'), None)
ai_trend = next((p for p in old_data['projects'] if p['slug'] == 'ai-trend-analyser'), None)

# Update descriptions/tags to match the safe boundary/reliability theme
if ai_portfolio:
    ai_portfolio['name'] = "AI Portfolio Intelligence Engine"
    ai_portfolio['myRole'] = "Built a fallback-enabled RAG system with PGVector and Gemini."
    ai_portfolio['validation'] = "Validated fallback logic simulating API 429 rate limits, ensuring zero downtime."

if ai_trend:
    ai_trend['name'] = "AI Trend Analyzer Pipeline"
    ai_trend['myRole'] = "Built a Kafka-based automated data pipeline with LangChain."
    ai_trend['validation'] = "Implemented structured JSON schema validation to mitigate LLM hallucinations during extraction."

# Read current content
with open('/Users/swastik/portfolio/my-portfolio/portfolio/src/data/content.json', 'r') as f:
    current_data = json.load(f)

# Insert the projects right after the first project (CrawlMindAI)
if ai_portfolio and ai_trend:
    current_data['projects'].insert(1, ai_portfolio)
    current_data['projects'].insert(2, ai_trend)

# Write back
with open('/Users/swastik/portfolio/my-portfolio/portfolio/src/data/content.json', 'w') as f:
    json.dump(current_data, f, indent=2)

print("Updated content.json successfully.")
