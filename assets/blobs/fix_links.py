import os
import re

def fix_links(directory):
    for root, _, files in os.walk(directory):
        for file in files:
            if not file.endswith('.md'):
                continue
                
            filepath = os.path.join(root, file)
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
                
            headings = []
            for line in content.splitlines():
                match = re.match(r'^(#+)\s+(.+)$', line)
                if match:
                    headings.append(match.group(2).strip())
                    
            def generate_anchor(text):
                anchor = text.lower()
                anchor = re.sub(r'[^\w\s-]', '', anchor)
                anchor = re.sub(r'[-\s]+', '-', anchor).strip('-')
                return anchor

            def replacer(match):
                bang = match.group(1)
                text = match.group(2)
                url = match.group(3)
                
                url_base = url.split('#')[0].split('?')[0]
                if url_base == file or url_base == f'./{file}' or url_base == "":
                    clean_text = re.sub(r'^[\d\.]+\s+', '', text)
                    if clean_text in headings:
                        return f'{bang}[{text}](#{generate_anchor(clean_text)})'
                    
                    for h in headings:
                        if h.lower() == text.lower() or h.lower() == clean_text.lower():
                            return f'{bang}[{text}](#{generate_anchor(h)})'
                            
                return match.group(0)

            new_content = re.sub(r'(!?)\[([^\]]+)\]\(([^)]+)\)', replacer, content)
            
            if new_content != content:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(new_content)

if __name__ == '__main__':
    fix_links('/media/emo/data1/projects/wiki.osdev.org/markdown_wiki_organized')
