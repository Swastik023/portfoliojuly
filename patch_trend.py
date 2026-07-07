import re

with open('/Users/swastik/portfolio/my-portfolio/portfolio/src/components/sections/Projects.tsx', 'r') as f:
    content = f.read()

# Fix AITrendVisual
content = content.replace('<ElectricBorder color="var(--neon-green)" borderRadius={12}>', '<ElectricBorder color="var(--neon-green)" borderRadius={12} className="w-full h-full">')
content = content.replace('<div className="w-full bg-[var(--bg-soft)] p-6 rounded-xl flex flex-col gap-3 font-mono text-[13px]">', '<div className="w-full h-full bg-[var(--bg-soft)] p-6 rounded-xl flex flex-col gap-3 font-mono text-[13px]">')

with open('/Users/swastik/portfolio/my-portfolio/portfolio/src/components/sections/Projects.tsx', 'w') as f:
    f.write(content)

