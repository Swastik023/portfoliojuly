import re

with open('/Users/swastik/portfolio/my-portfolio/portfolio/src/components/sections/Pipeline.tsx', 'r') as f:
    content = f.read()

# Add imports
imports_to_add = "import { useState } from 'react';\nimport { DetailPanel, STAGES, Stage } from './PipelineDetailPanel';\nimport './pipeline.css';\n"
content = content.replace("import TextDecrypted from '../reactbits/TextDecrypted';", "import TextDecrypted from '../reactbits/TextDecrypted';\n" + imports_to_add)

# Add state
content = content.replace("export default function Pipeline() {", "export default function Pipeline() {\n  const [activeStage, setActiveStage] = useState<Stage | null>(null);")

# Update SpotlightCard to be a button or have onClick
card_content_str = "const cardContent = ("
new_card_content_str = """
              const stageData = idx < STAGES.length ? STAGES[idx] : STAGES[STAGES.length - 1];
              const cardContent = (
                <div onClick={() => setActiveStage(stageData)} className="cursor-pointer w-full group">
                  <SpotlightCard className={`flex flex-col items-center text-center p-6 w-full md:w-36 rounded-2xl bg-[var(--surface-1)] transition-transform duration-200 group-hover:-translate-y-1 ${stage.accent ? 'border-none' : 'border border-[var(--outline-variant)]'}`}>
"""
content = content.replace(card_content_str, new_card_content_str)
content = content.replace("</SpotlightCard>\n              );", "</SpotlightCard>\n                </div>\n              );")

# Add DetailPanel at the end
content = content.replace("</Section>\n  );\n}", "</Section>\n      <DetailPanel stage={activeStage} onClose={() => setActiveStage(null)} />\n    </>\n  );\n}")
content = content.replace("return (\n    <Section", "return (\n    <>\n      <Section")

with open('/Users/swastik/portfolio/my-portfolio/portfolio/src/components/sections/Pipeline.tsx', 'w') as f:
    f.write(content)

print("Patched Pipeline.tsx successfully.")
