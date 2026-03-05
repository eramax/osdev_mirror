import os
import shutil
import re
import sys
from urllib.parse import urlparse, unquote

def get_mapping_rules():
    raw_categories = {
        "Architecture/x86_64": ["x86_64", "AMD64", "Long_Mode", "EM64T"],
        "Architecture/x86": ["A20", "CPUID", "Protected_Mode", "x86", "A.out", "8086", "Real_Mode", "Unreal_Mode", "A20Line", "Segmentation", "Global_Descriptor_Table", "Local_Descriptor_Table"],
        "Architecture/ARM": ["ARM", "AArch64", "Raspberry_Pi", "Beagleboard"],
        "Architecture/MIPS": ["MIPS"],
        "Architecture/RISC-V": ["RISC-V", "RISCV"],
        "Architecture/Other_Architectures": ["Alpha", "PowerPC", "SPARC", "PA-RISC", "M68k", "Itanium", "S390", "IA-64", "UltraSPARC"],
        
        "Hardware_&_Drivers/Bus": ["PCI", "USB", "ISA", "AGP", "LPC"],
        "Hardware_&_Drivers/Storage": ["ATA", "AHCI", "NVMe", "Floppy", "IDE", "SATA", "SCSI", "FDC", "SD_Card", "Optical_Drive"],
        "Hardware_&_Drivers/Input": ["PS2_Keyboard", "Mouse_Input", "Keyboard", "8042", "Mouse"],
        "Hardware_&_Drivers/Video": ["VGA", "VESA", "Intel_HD_Graphics", "EDID", "GOP", "DisplayPort", "Video", "BGA", "Graphics", "SVGA"],
        "Hardware_&_Drivers/Network": ["RTL8139", "E1000", "Intel_8254x", "Ne2000", "Network", "RTL8169", "Ethernet"],
        "Hardware_&_Drivers/Timers": ["PIT", "RTC", "HPET", "APIC_Timer", "Timer", "Time"],
        "Hardware_&_Drivers/Other_Hardware": ["Hardware", "CMOS", "DMA", "Serial_Port", "PC_Speaker", "Sound", "AC97", "UART", "Audio", "Parallel_port"],
        
        "Booting_&_Firmware/Boot": ["Boot_Sequence", "Multiboot", "Boot", "PXE", "Stivale", "A20"],
        "Booting_&_Firmware/Bootloaders": ["GRUB", "Limine", "Bootloader", "LILO", "SysLinux", "U-Boot", "El-Torito", "BOOTBOOT"],
        "Booting_&_Firmware/Firmware": ["BIOS", "UEFI", "OVMF", "Firmware", "SMBIOS", "Coreboot", "EDK2"],
        "Booting_&_Firmware/ACPI": ["ACPI", "AML", "DSDT", "RSDP", "RSDT", "FADT", "MADT", "SSDT", "UACPI"],
        
        "OS_Development_&_Theory/Memory_Management": ["Paging", "Page_Frame_Allocation", "Memory", "GDT", "MMU", "Heap", "Virtual_Memory", "Physical_Memory", "TLB", "Page_Tables"],
        "OS_Development_&_Theory/Processes_&_Threads": ["Context_Switching", "Scheduler", "Thread", "Task", "Process", "Multitasking", "Scheduling", "Deadlock"],
        "OS_Development_&_Theory/Filesystems": ["FAT", "Ext2", "Ext3", "Ext4", "VFS", "ISO_9660", "NTFS", "Filesystem", "ExFAT", "ZFS", "Initrd", "HFS", "JFFS2", "UDF", "File_Systems"],
        "OS_Development_&_Theory/Interrupts": ["IDT", "ISR", "APIC", "PIC", "Interrupt", "IRQ", "Exceptions", "NMI", "Double_Fault", "Triple_Fault"],
        "OS_Development_&_Theory/IPC": ["IPC", "Message_Passing", "Shared_Memory", "Semaphore", "Mutex", "Doors", "Unix_Pipes"],
        "OS_Development_&_Theory/OS_Design": ["Microkernel", "Monolithic", "Exokernel", "Kernel", "Nanokernel", "Multikernel", "Hybrid_Kernel"],
        
        "Development_Tools_&_Languages/Toolchain": ["GCC_Cross-Compiler", "LD", "Make", "Toolchain", "Linker", "Binutils", "Cross-Compiler", "GCC", "Clang", "LLVM", "Makefile", "CMake"],
        "Development_Tools_&_Languages/Languages": ["C++", "Rust", "Assembly", "Ada", "Pascal", "Go", "BASIC", "Python", "Java", "Lisp", "CSharp", "C_Sharp", "Haskell", "D_Bare_Bones", "C_Library", "C"],
        "Development_Tools_&_Languages/Debugging": ["GDB", "Bochs", "QEMU", "Debug", "Emulator", "VirtualBox", "VMware"],
        "Development_Tools_&_Languages/Formats": ["ELF", "PE", "Format", "Executable", "A.out", "MACH-O", "COFF", "DWARF"],
        
        "Misc_&_Community/Tutorials": ["Bare_Bones", "Babystep", "Tutorial", "Meaty_Skeleton", "Getting_Started"],
        "Misc_&_Community/Projects": ["Notable_Projects", "Projects"],
        "Misc_&_Community/Meta": ["FAQ", "Main_Page", "OSDevWiki", "Required_Knowledge", "Manual_Of_Style", "Troubleshooting"],
    }
    
    # Flatten into a list of (keyword, category) pairs, sorted by keyword length descending
    # to avoid greedy matching issues (e.g. 'x86_64' before 'x86')
    rules = []
    for cat, kws in raw_categories.items():
        for kw in kws:
            rules.append((kw, cat))
            
    rules.sort(key=lambda x: len(x[0]), reverse=True)
    return rules

RULES = get_mapping_rules()

def determine_category(filepath, filename):
    # Anything in the 'images' folder goes to assets/images
    if 'images/' in filepath or filepath.startswith('images/'):
        return "assets/images"
    
    if not filename.lower().endswith('.md'):
        return "assets/blobs"
        
    name_no_ext = os.path.splitext(filename)[0].lower()
    words = re.split(r'[_.\-]', name_no_ext)
        
    for kw, cat in RULES:
        kw_lower = kw.lower()
        if len(kw) <= 3:
            # Need strict boundary match for short keywords
            if kw_lower == name_no_ext or kw_lower in words:
                return cat
        else:
            if kw_lower in name_no_ext:
                return cat
            
    # Default
    return "Uncategorized"

def compute_relative_path(from_path, to_path):
    # Compute relative path for links correctly
    from_dir = os.path.dirname(from_path)
    if not from_dir:
        from_dir = "."
    rel = os.path.relpath(to_path, from_dir)
    return rel.replace('\\', '/')

def canonicalize(name):
    # Remove common URL punctuation mismatches
    name = name.lower()
    if name.endswith('.md'):
        name = name[:-3]
    name = re.sub(r'[?!(),]', '', name)
    return name

def rewrite_links_in_content(content, old_relative_path, path_map, basename_map, fuzzy_basename_map):
    """
    path_map: dict of {old_relative_path: new_relative_path}
    basename_map: dict of {basename: new_relative_path} as fallback
    fuzzy_basename_map: dict of {canonicalize(basename): new_relative_path} as fuzzy fallback
    old_relative_path: the old path of the current file being processed
    """
    def replacer(match):
        prefix = match.group(1) # [text] or ![text]
        url_raw = match.group(2).strip()
        
        parts = url_raw.split(None, 1)
        if not parts:
            return match.group(0)
            
        if len(parts) > 1:
            if not (parts[1].startswith('"') or parts[1].startswith("'")):
                return match.group(0) # False positive like [foo](int bar)
                
        url = parts[0]
        
        # Valid links from our wiki generally have extensions or are absolute
        if not re.search(r'\.(md|png|jpg|jpeg|gif|svg|pdf)($|#|\?)', url, re.IGNORECASE) and not url.startswith(('http', 'https', 'ftp', 'mailto', 'data', '//', '#')):
            return match.group(0)

        title_part = " " + parts[1] if len(parts) > 1 else ""
        
        parsed = urlparse(url)
        if parsed.scheme in ('http', 'https', 'ftp', 'mailto', 'data') or url.startswith('//') or url.startswith('#'):
            return f"{prefix}({url}{title_part})"
            
        old_dir = os.path.dirname(old_relative_path)
        old_target = os.path.normpath(os.path.join(old_dir, unquote(parsed.path)))
        old_target = old_target.replace('\\', '/')
        
        new_target = None
        if old_target in path_map:
            new_target = path_map[old_target]
        elif old_target + '.md' in path_map:
            new_target = path_map[old_target + '.md']
        else:
            basename = os.path.basename(old_target)
            if basename in basename_map:
                new_target = basename_map[basename]
            elif basename + '.md' in basename_map:
                new_target = basename_map[basename + '.md']
            else:
                canon = canonicalize(basename)
                if canon in fuzzy_basename_map:
                    new_target = fuzzy_basename_map[canon]
                
        if new_target:
            new_current = path_map[old_relative_path]
            new_url = compute_relative_path(new_current, new_target)
            if parsed.fragment:
                new_url += "#" + parsed.fragment
            if parsed.query:
                # technically wiki doesn't really have queries in md links but handled for robustness
                new_url += "?" + parsed.query
                
            return f"{prefix}({new_url}{title_part})"
        
        return f"{prefix}({url}{title_part})"
        
    # Markdown links: [text](href) or ![alt](src)
    # support one level of nested parentheses for cases like System_Initialization_(x86)
    content = re.sub(r'(\!?\[.*?\])\(((?:[^)(]+|\([^)(]*\))*)\)', replacer, content)
    
    # HTML links: <a href="href"> or <img src="src">
    def html_replacer(match):
        tag = match.group(1)
        attr = match.group(2)
        url = match.group(3)
        rest = match.group(4)
        
        parsed = urlparse(url)
        if parsed.scheme in ('http', 'https', 'ftp', 'mailto', 'data') or url.startswith('//') or url.startswith('#'):
            return f"<{tag} {attr}=\"{url}\"{rest}>"
            
        old_dir = os.path.dirname(old_relative_path)
        old_target = os.path.normpath(os.path.join(old_dir, unquote(parsed.path)))
        old_target = old_target.replace('\\', '/')
        
        new_target = None
        if old_target in path_map:
            new_target = path_map[old_target]
        elif old_target + '.md' in path_map:
            new_target = path_map[old_target + '.md']
        else:
            basename = os.path.basename(old_target)
            if basename in basename_map:
                new_target = basename_map[basename]
            elif basename + '.md' in basename_map:
                new_target = basename_map[basename + '.md']
            else:
                canon = canonicalize(basename)
                if canon in fuzzy_basename_map:
                    new_target = fuzzy_basename_map[canon]
                
        if new_target:
            new_current = path_map[old_relative_path]
            new_url = compute_relative_path(new_current, new_target)
            if parsed.fragment:
                new_url += "#" + parsed.fragment
            return f"<{tag} {attr}=\"{new_url}\"{rest}>"
            
        return f"<{tag} {attr}=\"{url}\"{rest}>"

    # Naive matcher for html href/src
    content = re.sub(r'<(a|img|link)\s+(href|src)=["\']([^"\']+)["\']([^>]*)>', html_replacer, content)
    
    return content

def main(input_dir, output_dir):
    os.makedirs(output_dir, exist_ok=True)
    
    path_map = {} # old_relative_path -> new_relative_path
    basename_map = {}
    fuzzy_basename_map = {}
    file_list = []
    
    # Pass 1: Plan routing
    for root, dirs, files in os.walk(input_dir):
        # We need to make sure we do not self-crawl output if it's nested
        if os.path.abspath(output_dir).startswith(os.path.abspath(root)):
            dirs[:] = [d for d in dirs if os.path.abspath(os.path.join(root, d)) != os.path.abspath(output_dir)]

        for file in files:
            full_path = os.path.join(root, file)
            # normalize rel_path
            rel_path = os.path.relpath(full_path, input_dir).replace('\\', '/')
            
            cat = determine_category(rel_path, file)
            new_rel_path = os.path.join(cat, os.path.basename(file)).replace('\\', '/')
            
            # Handle collision by appending a number if needed
            original_new_rel_path = new_rel_path
            counter = 1
            existing_values = set(path_map.values())
            while new_rel_path in existing_values:
                base, ext = os.path.splitext(original_new_rel_path)
                new_rel_path = f"{base}_{counter}{ext}"
                counter += 1
                
            path_map[rel_path] = new_rel_path
            
            # Prioritize standard names in basename_map (don't overwrite if existing without a good reason)
            # Actually, just assign it. The last one wins, but wiki filenames are mostly unique.
            basename = os.path.basename(rel_path)
            basename_map[basename] = new_rel_path
            fuzzy_basename_map[canonicalize(basename)] = new_rel_path
            
            file_list.append((full_path, rel_path, new_rel_path))
            
    print(f"Discovered {len(file_list)} files. Beginning reorganization...")
    
    # Pass 2: Copy and Rewrite
    success_count = 0
    fail_count = 0
    
    for full_path, old_rel, new_rel in file_list:
        target_path = os.path.join(output_dir, new_rel)
        os.makedirs(os.path.dirname(target_path), exist_ok=True)
        
        is_md = new_rel.endswith('.md')
        
        if is_md:
            try:
                with open(full_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                    
                new_content = rewrite_links_in_content(content, old_rel, path_map, basename_map, fuzzy_basename_map)
                
                with open(target_path, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                success_count += 1
            except Exception as e:
                print(f"Error processing text of {old_rel}: {e}")
                # Fallback to pure copy
                shutil.copy2(full_path, target_path)
                fail_count += 1
        else:
            try:
                shutil.copy2(full_path, target_path)
                success_count += 1
            except Exception as e:
                print(f"Error copying asset {old_rel}: {e}")
                fail_count += 1
            
    print(f"Organization complete! {success_count} files processed. {fail_count} failures.")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python organize_wiki.py <input> <output>")
        sys.exit(1)
    
    main(sys.argv[1], sys.argv[2])
