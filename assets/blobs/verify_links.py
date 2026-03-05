import os
import re
from urllib.parse import urlparse, unquote
import sys

def verify_links(directory):
    md_files = []
    for root, _, files in os.walk(directory):
        for file in files:
            if file.endswith('.md'):
                md_files.append(os.path.join(root, file))
                
    total_links = 0
    broken_links = 0
    broken_details = []
    
    # regex for markdown links
    link_pattern = re.compile(r'!?\[.*?\]\(((?:[^)(]+|\([^)(]*\))*)\)')
    html_pattern = re.compile(r'<(?:a|img|link)\s+(?:href|src)=["\']([^"\']+)["\'][^>]*>')
    
    for filepath in md_files:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
            
        links = link_pattern.findall(content) + html_pattern.findall(content)
        
        file_dir = os.path.dirname(filepath)
        
        for raw_link in links:
            parts = raw_link.strip().split(None, 1)
            if not parts:
                continue
            
            if len(parts) > 1:
                # If it's a markdown link title format, it must start with quotes.
                # If not, it's a false positive code match like `[Array](int x)`
                if not (parts[1].startswith('"') or parts[1].startswith("'")):
                    continue
                    
            url = parts[0]
            
            # Additional safety: our script mandates extensions or absolute URLs for all internal links
            if not re.search(r'\.(md|png|jpg|jpeg|gif|svg|pdf)($|#|\?)', url, re.IGNORECASE) and not url.startswith(('http', 'https', 'ftp', 'mailto', 'data', '//', '#')):
                continue
            
            parsed = urlparse(url)
            # Skip absolute or external links or fragment only
            if parsed.scheme in ('http', 'https', 'ftp', 'mailto', 'data') or url.startswith('//') or not parsed.path:
                continue
                
            total_links += 1
            path = unquote(parsed.path)
            if parsed.query:
                path += '?' + unquote(parsed.query)
            
            target_path = os.path.normpath(os.path.join(file_dir, path))
            
            if not os.path.exists(target_path):
                # allow for anchors / missing extensions perhaps, but here they should exactly match
                broken_links += 1
                broken_details.append(f"Broken link in {os.path.relpath(filepath, directory)}: {url} (resolved to {os.path.relpath(target_path, directory)})")

    print(f"Verified {total_links} relative links across {len(md_files)} files.")
    print(f"Found {broken_links} broken links.")
    
    if broken_details:
        print("\nSample of broken links:")
        for detail in broken_details[:50]:
            print(detail)
            
if __name__ == "__main__":
    verify_links(sys.argv[1])
