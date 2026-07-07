import re

with open('/Users/swastik/portfolio/my-portfolio/portfolio/src/components/sections/Projects.tsx', 'r') as f:
    content = f.read()

# Import TiltedCard
content = content.replace("import FadeContent from '../reactbits/FadeContent';", "import FadeContent from '../reactbits/FadeContent';\nimport TiltedCard from '../reactbits/TiltedCard';")

# Wrap the SpotlightCard with TiltedCard
content = content.replace("<SpotlightCard className=", "<TiltedCard tiltAmount={15}>\n                <SpotlightCard className=")
content = content.replace("</SpotlightCard>\n            </FadeContent>", "</SpotlightCard>\n              </TiltedCard>\n            </FadeContent>")

with open('/Users/swastik/portfolio/my-portfolio/portfolio/src/components/sections/Projects.tsx', 'w') as f:
    f.write(content)

print("Patched Projects.tsx successfully.")
