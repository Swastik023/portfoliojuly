import re

with open('/Users/swastik/portfolio/my-portfolio/portfolio/src/components/sections/Experience.tsx', 'r') as f:
    content = f.read()

# Replace tags block
old_tags = """      <div className="mt-auto flex flex-wrap gap-2">
        {exp.tags.map(tag => (
          <span 
            key={tag}
            className="px-4 py-2 border border-[var(--outline-variant)] rounded-full font-sans text-[13px] text-[var(--text-muted)] hover:text-[var(--text-primary)] hover:bg-white/5 transition-colors"
          >
            {tag}
          </span>
        ))}
      </div>"""

new_tags = """      <div className="mt-auto flex flex-wrap gap-2">
        {exp.tags.map((tag, idx) => (
          <AnimatedContent key={tag} delay={idx * 0.1} direction="vertical" distance={15}>
            <span 
              className="px-4 py-2 border border-[var(--outline-variant)] rounded-full font-sans text-[13px] text-[var(--text-muted)] hover:text-[var(--text-primary)] hover:bg-white/5 transition-colors block"
            >
              {tag}
            </span>
          </AnimatedContent>
        ))}
      </div>"""

if old_tags in content:
    content = content.replace(old_tags, new_tags)

# Import AnimatedContent
if 'import AnimatedContent' not in content:
    content = content.replace("import ScrollStack, { ScrollStackItem } from '../reactbits/scroll-stack';", "import ScrollStack, { ScrollStackItem } from '../reactbits/scroll-stack';\nimport AnimatedContent from '../reactbits/AnimatedContent';")

with open('/Users/swastik/portfolio/my-portfolio/portfolio/src/components/sections/Experience.tsx', 'w') as f:
    f.write(content)

