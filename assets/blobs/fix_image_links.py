#!/usr/bin/env python3
"""
Fix image links in markdown files.
Converts links from .md wrapper files to direct image links in assets/images/.
Also ensures all image links use proper markdown image syntax (![alt](url)).
"""

import os
import re


def fix_image_links(directory):
    """Fix image links in all markdown files in the given directory."""
    
    # Build a mapping of image filenames to their assets path
    # We need to find all images in assets/images/
    assets_images_dir = os.path.join(directory, 'assets', 'images')
    
    # Get all image files in assets/images/
    image_extensions = {'.png', '.jpg', '.jpeg', '.gif', '.svg', '.webp'}
    available_images = set()
    
    if os.path.exists(assets_images_dir):
        for filename in os.listdir(assets_images_dir):
            ext = os.path.splitext(filename)[1].lower()
            if ext in image_extensions:
                available_images.add(filename)
    
    print(f"Found {len(available_images)} images in assets/images/")
    
    # Pattern to match image links that point to .md wrapper files
    # Matches: [text](path/to/something.png.md) or [text](path/to/something.jpg.md)
    image_link_pattern = r'(!?)\[([^\]]*)\]\(([^)]*\.(png|jpg|jpeg|gif|svg|webp)(\.md)?)\)'
    
    for root, _, files in os.walk(directory):
        for file in files:
            if not file.endswith('.md'):
                continue
            
            # Skip files in assets directory
            if 'assets' in root:
                continue
                
            filepath = os.path.join(root, file)
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()
            except (UnicodeDecodeError, IOError) as e:
                print(f"Error reading {filepath}: {e}")
                continue
            
            changes_made = False
            
            def replacer(match):
                nonlocal changes_made
                bang = match.group(1)  # '!' for images, '' for links
                text = match.group(2)  # link text
                url = match.group(3)   # link URL (may include .md extension)
                
                # Remove .md extension if present
                url = url.replace('.md', '')
                
                # Extract the actual image filename
                image_filename = os.path.basename(url)
                
                # Check if this image exists in assets/images/
                if image_filename in available_images:
                    # Calculate relative path from current file to assets/images/
                    rel_to_assets = os.path.relpath(assets_images_dir, os.path.dirname(filepath))
                    new_url = os.path.join(rel_to_assets, image_filename)
                    # Normalize path separators for URLs
                    new_url = new_url.replace('\\', '/')
                    
                    changes_made = True
                    # Always use ! for images to make them display properly
                    return f'![{text}]({new_url})'
                
                # Return unchanged if image not found
                return match.group(0)
            
            new_content = re.sub(image_link_pattern, replacer, content)
            
            if changes_made:
                try:
                    with open(filepath, 'w', encoding='utf-8') as f:
                        f.write(new_content)
                    print(f"Fixed: {filepath}")
                except IOError as e:
                    print(f"Error writing {filepath}: {e}")


if __name__ == '__main__':
    fix_image_links('/media/emo/data1/projects/wiki.osdev.org/markdown_wiki_organized')
