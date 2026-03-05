import os
import shutil
import re
import sys
from urllib.parse import unquote, urlparse
from bs4 import BeautifulSoup
from markdownify import markdownify as md

def is_html_file(filepath):
    """Detect if a file is an HTML file either by extension or sniffing the contents."""
    if filepath.lower().endswith(('.html', '.htm')):
        return True
    
    # Try reading the first kilobyte to see if it looks like HTML
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            chunk = f.read(1024)
            if re.search(r'<!DOCTYPE\s+html', chunk, re.IGNORECASE) or re.search(r'<html', chunk, re.IGNORECASE):
                return True
    except Exception:
        pass
        
    return False

def get_logical_path(path_str, is_html=True, is_url=False):
    """
    Given an original filename or a URL href, compute its new logical path in our standard format.
    Namespaces (like Category:, Talk:) will be converted into directories.
    """
    path = path_str
    
    if is_url:
        parsed = urlparse(path_str)
        
        # External or anchor links should remain unchanged
        if parsed.scheme in ('http', 'https', 'mailto', 'ftp', 'data') or path_str.startswith('//'):
            return path_str
        if path_str.startswith('#'):
            return path_str
    
        path = unquote(parsed.path)
        
        # Trim leading relative or absolute directory markers
        if path.startswith('./'):
            path = path[2:]
        elif path.startswith('/'):
            path = path[1:]
    
        # Handle wiki URL styles (index.php?title=XYZ)
        if not path or path.endswith('index.php'):
            query = parsed.query
            if 'title=' in query:
                match = re.search(r'title=([^&]+)', query)
                if match:
                    path = unquote(match.group(1))
                else:
                    return path_str
            else:
                # Not a title query, just keep original if path is empty
                if not path:
                    return path_str
    else:
        # Clean up OS paths to use forward slashes for logical reasoning
        path = path.replace('\\', '/')
        if '?' in path:
            path = path.split('?')[0]

    # Process logical path grouping
    if is_html:
        # Strip existing html extensions
        if path.lower().endswith('.html'):
            path = path[:-5]
        elif path.lower().endswith('.htm'):
            path = path[:-4]
            
        # Group files into directories using namespace rules (replace colons and encoded slashes)
        path = path.replace(':', '/').replace('%2F', '/')
        if not path.endswith('.md'):
            path = path + '.md'
    else:
        # Keep original extension for non-html assets, but process standardizing
        path = path.replace(':', '/').replace('%2F', '/')
        
    return path

def compute_relative_path(from_logical, to_logical):
    """Calculate the relative path between two logical paths."""
    if to_logical.startswith(('http://', 'https://', 'ftp://', 'mailto:', 'data:', '#', '//')):
        return to_logical
        
    from_dir = os.path.dirname(from_logical)
    if not from_dir:
        return to_logical
    
    # Use os.path logic to determine back steps and target
    rel_path = os.path.relpath(to_logical, from_dir)
    # Ensure forward slashes for URLs
    return rel_path.replace('\\', '/')

def convert_file(filepath, base_dir, out_dir):
    try:
        rel_path = os.path.relpath(filepath, base_dir)
        is_html = is_html_file(filepath)
        
        # Determine its final tree destination relative to out_dir
        logical_path = get_logical_path(rel_path, is_html=is_html, is_url=False)
        target_path = os.path.join(out_dir, logical_path)
        
        # Ensure directory structures are built
        os.makedirs(os.path.dirname(target_path), exist_ok=True)
        
        # Bypass HTML parsing entirely for non-HTML files, simply copy to new destination
        if not is_html:
            shutil.copy2(filepath, target_path)
            return True, logical_path
            
        # It's HTML: extract content & rewrite links
        with open(filepath, 'r', encoding='utf-8', errors='replace') as f:
            content = f.read()
            
        soup = BeautifulSoup(content, 'html.parser')
        
        # 1. Extract Metadata for our target Markdown Frontmatter
        title = ""
        title_tag = soup.find('h1', id='firstHeading')
        if title_tag:
            title = title_tag.get_text(strip=True)
        elif soup.title:
            title = soup.title.get_text(strip=True).replace(' - OSDev Wiki', '').strip()
            
        date = ""
        date_li = soup.find('li', id='footer-info-lastmod')
        if date_li:
            date = date_li.get_text(strip=True).replace('This page was last edited on', '').strip()
            
        # 2. Limit extraction to main content if we're dealing with a MediaWiki page
        main_content = soup.find('div', id='mw-content-text')
        # Fallback to the body chunk if mw-content-text is mysteriously absent
        if not main_content:
            main_content = soup.find('body') or soup
            
        # 3. Process and repair links for the new nested relative directories
        for a in main_content.find_all('a', href=True):
            old_href = a['href']
            
            # Check if attempting to reach an asset using standard MediaWiki internal routing
            target_is_html = True
            if 'File:' in old_href or old_href.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.pdf', '.svg')):
                 target_is_html = False
                 
            target_logical = get_logical_path(old_href, is_html=target_is_html, is_url=True)
            
            # Rewrite element
            new_href = compute_relative_path(logical_path, target_logical)
            a['href'] = new_href
            
        # 4. Process image embeddings to resolve asset linking precisely
        for img in main_content.find_all('img', src=True):
            old_src = img['src']
            target_logical = get_logical_path(old_src, is_html=False, is_url=True)
            new_src = compute_relative_path(logical_path, target_logical)
            img['src'] = new_src
            
        # 5. Transform structured HTML object directly to Markdown String
        md_text = md(str(main_content), heading_style="ATX", bypass_tables=False)
        
        # Markdown cleanup (collapsing repetitive newlines generally spawned from empty divs)
        md_text = re.sub(r'\n{3,}', '\n\n', md_text)
        
        # 6. Compose file: Frontmatter Header + Raw Markdown string
        frontmatter = "---\n"
        if title:
            safe_title = title.replace('"', '\\"')
            frontmatter += f'title: "{safe_title}"\n'
        if date:
            frontmatter += f'date: "{date}"\n'
        frontmatter += "---\n\n"
        
        final_md = frontmatter + md_text.strip() + "\n"
        
        with open(target_path, 'w', encoding='utf-8') as f:
            f.write(final_md)
            
        return True, logical_path
        
    except Exception as e:
        return False, str(e)

if __name__ == '__main__':
    if len(sys.argv) < 3:
        print("Usage: python wiki_html_to_md.py <input_directory> <output_directory>")
        sys.exit(1)
        
    input_dir = sys.argv[1]
    output_dir = sys.argv[2]
    
    # Avoid writing into the root while crawling it
    os.makedirs(output_dir, exist_ok=True)
    
    print(f"Aggregating from {input_dir} and placing unified tree indexing into {output_dir}...")
    
    success_count = 0
    fail_count = 0
    skipped_count = 0
    
    for root, dirs, files in os.walk(input_dir):
        # Exclude hidden directories like .venv or .git
        dirs[:] = [d for d in dirs if not d.startswith('.')]
        
        # Defend strictly against recursively hitting your output repository
        if os.path.abspath(output_dir).startswith(os.path.abspath(root)):
            dirs[:] = [d for d in dirs if os.path.abspath(os.path.join(root, d)) != os.path.abspath(output_dir)]
            
        for file in files:
            filepath = os.path.join(root, file)
            # Skip python scripts
            if file.endswith('.py'):
                continue
                
            success, result_state = convert_file(filepath, input_dir, output_dir)
            if success:
                success_count += 1
            else:
                print(f"Failed '{file}': {result_state}")
                fail_count += 1
                
    print(f"Complete! Converted: {success_count} files | Failures: {fail_count} files")
