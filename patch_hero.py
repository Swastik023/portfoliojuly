import re

with open('/Users/swastik/portfolio/my-portfolio/portfolio/src/components/sections/Hero.tsx', 'r') as f:
    content = f.read()

# Add import
if 'import ShinyText' not in content:
    content = content.replace("import Magnet from '../reactbits/MagnetButtons';", "import Magnet from '../reactbits/MagnetButtons';\nimport ShinyText from '../reactbits/ShinyText';")

# Replace text
content = content.replace("Download Resume", "<ShinyText text=\"Download Resume\" disabled={false} speed={3} className=\"\" />")

with open('/Users/swastik/portfolio/my-portfolio/portfolio/src/components/sections/Hero.tsx', 'w') as f:
    f.write(content)
