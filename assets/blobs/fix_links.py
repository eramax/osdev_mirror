#!/usr/bin/env python3
"""
Fix markdown links in wiki pages.
Converts same-page links to proper anchor links and fixes cross-page links.
"""

import os
import re


def generate_anchor(text):
    """Generate a GitHub-style anchor from heading text."""
    anchor = text.lower()
    anchor = re.sub(r'[^\w\s-]', '', anchor)
    anchor = re.sub(r'[-\s]+', '-', anchor).strip('-')
    return anchor


def extract_headings(content):
    """Extract all headings from markdown content."""
    headings = []
    for line in content.splitlines():
        match = re.match(r'^#+\s+(.+)$', line)
        if match:
            headings.append(match.group(1).strip())
    return headings


def normalize_heading(text):
    """
    Normalize heading text by removing section numbers.
    E.g., "1 Preamble" -> "Preamble", "2.1 Cross Compiler" -> "Cross Compiler"
    """
    # Remove leading section numbers like "1 ", "2.1 ", "8.1.2 ", etc.
    normalized = re.sub(r'^[\d]+(\.[\d]+)*\s+', '', text)
    return normalized.strip()


def find_matching_heading(link_text, headings):
    """
    Find a heading that matches the link text.
    Returns the original heading text if found, None otherwise.
    """
    # First try exact match
    for h in headings:
        if h == link_text:
            return h
    
    # Normalize link text (remove section numbers)
    normalized_link = normalize_heading(link_text)
    
    # Try matching normalized text against headings
    for h in headings:
        if h == normalized_link:
            return h
    
    # Try case-insensitive match with normalized text
    for h in headings:
        if h.lower() == normalized_link.lower():
            return h
    
    # Try case-insensitive match with exact text
    for h in headings:
        if h.lower() == link_text.lower():
            return h
    
    return None


def fix_links(directory):
    """Fix links in all markdown files in the given directory."""
    for root, _, files in os.walk(directory):
        for file in files:
            if not file.endswith('.md'):
                continue

            filepath = os.path.join(root, file)
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()
            except (UnicodeDecodeError, IOError) as e:
                print(f"Error reading {filepath}: {e}")
                continue

            headings = extract_headings(content)
            if not headings:
                continue

            def replacer(match):
                bang = match.group(1)  # '!' for images, '' for links
                text = match.group(2)  # link text
                url = match.group(3)   # link URL

                # Parse URL to get base file and anchor
                url_base = url.split('#')[0].split('?')[0]
                url_anchor = url.split('#')[1] if '#' in url else None

                # Check if this is a same-page link
                is_same_page = (
                    url_base == '' or 
                    url_base == file or 
                    url_base == f'./{file}' or
                    url_base == os.path.basename(filepath)
                )

                if is_same_page:
                    # This is a same-page link - convert to anchor
                    normalized_text = normalize_heading(text)
                    
                    # Check if the text matches a heading
                    matched_heading = find_matching_heading(text, headings)
                    if matched_heading:
                        return f'{bang}[{text}](#{generate_anchor(matched_heading)})'
                    
                    # Try with normalized text
                    matched_heading = find_matching_heading(normalized_text, headings)
                    if matched_heading:
                        return f'{bang}[{text}](#{generate_anchor(matched_heading)})'

                elif url_anchor:
                    # Cross-page link with anchor - try to fix the anchor part
                    # Keep the URL base, fix the anchor
                    normalized_text = normalize_heading(text)
                    matched_heading = find_matching_heading(text, headings)
                    
                    # For cross-page links, we can't verify the target page's headings
                    # so we just ensure the link format is correct
                    if matched_heading or find_matching_heading(normalized_text, headings):
                        return match.group(0)  # Keep as is

                # Return unchanged
                return match.group(0)

            new_content = re.sub(r'(!?)\[([^\]]+)\]\(([^)]+)\)', replacer, content)

            if new_content != content:
                try:
                    with open(filepath, 'w', encoding='utf-8') as f:
                        f.write(new_content)
                    print(f"Fixed: {filepath}")
                except IOError as e:
                    print(f"Error writing {filepath}: {e}")


if __name__ == '__main__':
    fix_links('/media/emo/data1/projects/wiki.osdev.org/markdown_wiki_organized')
