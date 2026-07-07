import re

with open('/Users/swastik/portfolio/my-portfolio/portfolio/src/components/sections/Projects.tsx', 'r') as f:
    content = f.read()

# 1. Add projects to featuredCases
new_cases = """  {
    slug: 'ai-portfolio-intelligence',
    title: 'AI Portfolio Intelligence Engine',
    category: 'AI Infra / RAG',
    problem: 'Static portfolios cannot surface relevant technical details dynamically based on deep user queries.',
    built: 'Production RAG chatbot with pgvector cosine similarity search and Gemini text-embedding-004.',
    validated: 'Tested graceful fallback logic using OpenRouter (Gemma 3) when simulating 429 rate limits.',
    result: 'Zero UI downtime during 15 RPM peak traffic limits, maintaining constant availability.',
    demoLink: '#',
    githubLink: '#'
  },
  {
    slug: 'ai-trend-analyser',
    title: 'AI Trend Analyzer Pipeline',
    category: 'Data Pipeline / LLM',
    problem: 'Identifying emerging technology trends across thousands of daily publications was too slow and manual.',
    built: 'Kafka-based ingestion pipeline with LangChain for extraction and LLM chaining.',
    validated: 'Used structured JSON parsing and few-shot prompting to validate and mitigate hallucination risk.',
    result: 'Automated insights extraction from 10,000+ daily publications with robust retry mechanisms.',
    demoLink: '#',
    githubLink: '#'
  }
];"""
content = content.replace("  }\n];", "  },\n" + new_cases)

# 2. Add visual components
new_visuals = """
function AIPortfolioVisual() {
  return (
    <div className="mt-8">
      <GlareHover className="w-full">
        <div className="w-full h-48 bg-[var(--surface-2)] border border-[var(--outline-variant)] rounded-xl flex items-center justify-center p-6 relative overflow-hidden">
          <div className="flex flex-col w-full h-full justify-between relative z-10 font-mono text-xs">
            <div className="flex justify-between items-center border-b border-[var(--outline-variant)] pb-2 mb-2">
               <span className="text-[var(--text-muted)]">query: "how did you optimize CI?"</span>
            </div>
            <div className="flex flex-col gap-2 opacity-80">
               <div className="flex justify-between"><span className="text-[var(--neon-blue)]">vector_search()</span><span className="text-[var(--text-muted)]">32ms</span></div>
               <div className="flex justify-between"><span className="text-[var(--neon-blue)]">llm_generation()</span><span className="text-[var(--text-muted)]">800ms</span></div>
               <div className="flex justify-between text-[#EF4444]"><span className="">API_429_RATE_LIMIT</span></div>
               <div className="flex justify-between"><span className="text-[var(--neon-green)]">fallback_trigger()</span><span className="text-[var(--text-muted)]">Gemma 3</span></div>
            </div>
          </div>
        </div>
      </GlareHover>
    </div>
  );
}

function AITrendVisual() {
  return (
    <div className="mt-8">
      <ElectricBorder color="var(--neon-green)" borderRadius={12}>
        <div className="w-full bg-[var(--bg-soft)] p-6 rounded-xl flex flex-col gap-3 font-mono text-[13px]">
          <div className="flex justify-between items-center border-b border-[var(--outline-variant)] pb-2 mb-2">
            <span className="text-[var(--text-muted)]">kafka_consumer.py</span>
            <span className="text-[var(--neon-green)]">ACTIVE</span>
          </div>
          <div className="flex justify-between">
            <TextDecrypted text="> Consuming 10k messages..." speed={30} />
          </div>
          <div className="flex justify-between">
            <TextDecrypted text="> Enforcing JSON Schema..." speed={40} />
            <span className="text-[var(--neon-blue)]">VALID</span>
          </div>
          <div className="flex justify-between">
            <TextDecrypted text="> Pushing to Dashboard..." speed={50} />
            <span className="text-[var(--neon-green)]">OK</span>
          </div>
        </div>
      </ElectricBorder>
    </div>
  );
}

function PipelineVisual() {"""
content = content.replace("function PipelineVisual() {", new_visuals)

# 3. Add to render loop
render_logic = """                      {project.slug === 'kubernetes-cicd-engine' && <PipelineVisual />}
                      {project.slug === 'ai-portfolio-intelligence' && <AIPortfolioVisual />}
                      {project.slug === 'ai-trend-analyser' && <AITrendVisual />}"""
content = content.replace("{project.slug === 'kubernetes-cicd-engine' && <PipelineVisual />}", render_logic)

with open('/Users/swastik/portfolio/my-portfolio/portfolio/src/components/sections/Projects.tsx', 'w') as f:
    f.write(content)

print("Updated Projects.tsx successfully.")
