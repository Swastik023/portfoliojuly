import re

with open('/Users/swastik/portfolio/my-portfolio/portfolio/src/components/sections/Projects.tsx', 'r') as f:
    content = f.read()

# Fix the unclosed TiltedCard. Wait, what did I actually do in my previous script?
# I replaced `<SpotlightCard className=` with `<TiltedCard tiltAmount={15}>\n                <SpotlightCard className=`
# So every `<SpotlightCard>` is preceded by `<TiltedCard>`.
# But the end tag `</TiltedCard>` was NOT inserted properly because `</SpotlightCard>\n            </FadeContent>` didn't match.
# In Projects.tsx, it's `</SpotlightCard>\n              </BorderGlow>`!
content = content.replace("</SpotlightCard>\n              </BorderGlow>", "</SpotlightCard>\n              </TiltedCard>\n              </BorderGlow>")

with open('/Users/swastik/portfolio/my-portfolio/portfolio/src/components/sections/Projects.tsx', 'w') as f:
    f.write(content)

print("Fixed Projects.tsx successfully.")
