#!/usr/bin/env python3
"""
Remove .md wrapper files for images.
These files are no longer needed since images are now directly linked from assets/images/.
"""

import os
import re


def remove_image_md_files(directory):
    """Remove all .md wrapper files for images."""
    
    image_extensions = ['.png', '.jpg', '.jpeg', '.gif', '.svg', '.webp']
    removed_count = 0
    skipped_count = 0
    
    for root, _, files in os.walk(directory):
        # Skip assets directory
        if 'assets' in root:
            continue
            
        for file in files:
            if not file.endswith('.md'):
                continue
            
            # Check if this is an image wrapper file
            # Pattern: something.png.md, something.jpg.md, etc.
            is_image_wrapper = False
            for ext in image_extensions:
                if file.lower().endswith(ext + '.md'):
                    is_image_wrapper = True
                    break
            
            if is_image_wrapper:
                filepath = os.path.join(root, file)
                try:
                    os.remove(filepath)
                    removed_count += 1
                    print(f"Removed: {filepath}")
                except OSError as e:
                    print(f"Error removing {filepath}: {e}")
            else:
                skipped_count += 1
    
    print(f"\nSummary:")
    print(f"  Removed: {removed_count} image wrapper files")
    print(f"  Skipped: {skipped_count} regular .md files")


if __name__ == '__main__':
    remove_image_md_files('/media/emo/data1/projects/wiki.osdev.org/markdown_wiki_organized')
