import re

with open('/Users/swastik/portfolio/my-portfolio/portfolio/src/components/sections/Projects.tsx', 'r') as f:
    content = f.read()

# Replace <div className="mt-8"> with <div className="mt-8 w-full h-full flex flex-col justify-center"> inside all visuals
# Using a simple regex
content = re.sub(r'<div className="mt-8">', '<div className="mt-8 w-full h-full flex flex-col justify-center">', content)

with open('/Users/swastik/portfolio/my-portfolio/portfolio/src/components/sections/Projects.tsx', 'w') as f:
    f.write(content)
