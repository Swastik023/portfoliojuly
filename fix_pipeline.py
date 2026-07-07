import re

with open('/Users/swastik/portfolio/my-portfolio/portfolio/src/components/sections/Pipeline.tsx', 'r') as f:
    content = f.read()

# Fix the duplicate SpotlightCard
bad_str = """                <SpotlightCard className={`flex flex-col items-center text-center p-6 w-full md:w-36 rounded-2xl bg-[var(--surface-1)] ${stage.accent ? 'border-none' : 'border border-[var(--outline-variant)]'}`}>"""
content = content.replace(bad_str, "")

with open('/Users/swastik/portfolio/my-portfolio/portfolio/src/components/sections/Pipeline.tsx', 'w') as f:
    f.write(content)

print("Fixed Pipeline.tsx duplicate tag.")
