# OSDev.org Wiki - Markdown Organized Mirror

A comprehensive, organized mirror of the [OSDev.org Wiki](https://wiki.osdev.org/) in Markdown format, structured for easy navigation and offline reference.

## Overview

This repository contains the OSDev.org wiki content converted to Markdown and organized into a logical directory structure. The OSDev wiki is the premier resource for operating system development, featuring 735+ articles and 200k+ forum posts covering everything from bootloaders to graphical user interfaces.

**Source:** [wiki.osdev.org](https://wiki.osdev.org/)  
**Community:** [OSDev Forums](https://forum.osdev.org/)

## Directory Structure

```
markdown_wiki_organized/
├── Architecture/              # CPU architectures and platform-specific details
│   ├── ARM/                   # ARM architecture documentation
│   ├── MIPS/                  # MIPS architecture documentation
│   ├── RISC-V/                # RISC-V architecture documentation
│   ├── x86/                   # 32-bit x86 architecture
│   ├── x86_64/                # 64-bit x86 (AMD64/Intel 64)
│   └── Other_Architectures/   # Additional CPU architectures
│
├── Booting_&_Firmware/        # Boot process, firmware, and bootloaders
│   ├── ACPI/                  # Advanced Configuration and Power Interface
│   ├── Boot/                  # Boot process documentation
│   ├── Bootloaders/           # Bootloader development guides
│   └── Firmware/              # BIOS, UEFI, and firmware interfaces
│
├── Development_Tools_&_Languages/
│   ├── Debugging/             # Debugging tools and techniques
│   ├── Formats/               # File formats (ELF, PE, etc.)
│   ├── Languages/             # Programming languages (C, C++, Assembly, etc.)
│   └── Toolchain/             # Compilers, linkers, and build tools
│
├── Hardware_&_Drivers/        # Hardware documentation and driver development
│   ├── Bus/                   # Bus systems (PCI, USB, etc.)
│   ├── Input/                 # Input devices (keyboard, mouse)
│   ├── Network/               # Network hardware and protocols
│   ├── Other_Hardware/        # Additional hardware components
│   ├── Storage/               # Storage devices (ATA, SATA, NVMe)
│   ├── Timers/                # Timer hardware (PIT, APIC, HPET)
│   └── Video/                 # Graphics hardware and framebuffers
│
├── OS_Development_&_Theory/   # Core OS development concepts
│   ├── Filesystems/           # File system implementations
│   ├── Interrupts/            # Interrupt handling
│   ├── IPC/                   # Inter-process communication
│   ├── Memory_Management/     # Virtual memory, paging, allocation
│   ├── OS_Design/             # Kernel architectures and design patterns
│   └── Processes_&_Threads/   # Process scheduling and threading
│
├── Misc_&_Community/          # Community resources and meta information
│   ├── Meta/                  # Wiki administration and categorization
│   ├── Projects/              # OS project showcase
│   └── Tutorials/             # Step-by-step tutorials
│
├── Uncategorized/             # Articles pending categorization
│
└── assets/                    # Images and media files
    ├── blobs/                 # Binary assets
    └── images/                # Wiki images and diagrams
```

## Content Categories

### 🖥️ OS Development
- [Introduction](Uncategorized/Introduction.md) - What is OS development and why?
- [History](Uncategorized/History.md) - History of operating systems
- [Getting Started](Misc_&_Community/Tutorials/Getting_Started.md) - Beginner guides
- [Troubleshooting](Misc_&_Community/Meta/Troubleshooting.md) - Common problems and solutions
- [FAQ](Misc_&_Community/Meta/FAQ.md) - Frequently asked questions
- [Tutorials](Misc_&_Community/Tutorials/Tutorials.md) - Comprehensive tutorials

### 📚 Resources
- [Books](Uncategorized/Books.md) - Recommended textbooks and references
- [Academic Papers](Uncategorized/Academic_Papers.md) - Research papers
- [Resources](Uncategorized/Resources.md) - Additional learning resources
- [Projects](Misc_&_Community/Projects/Projects.md) - OS project list
- [Non-English OSDev](Uncategorized/OSDev_(foreign_language).md) - Resources in other languages

### 💻 Programming Languages
- [Language Comparison](Uncategorized/Languages_3.md) - Choosing a language
- [Assembly](Development_Tools_&_Languages/Languages/Assembly.md) - Assembly language guides
- [C](Development_Tools_&_Languages/Languages/C.md) - C for OS development
- [C++](Development_Tools_&_Languages/Languages/C++.md) - C++ in kernels

### 🛠️ Development Tools
- [Tool Comparison](Uncategorized/Tool_Comparison.md) - Comparing development tools
- [Assemblers](Uncategorized/Assemblers_1.md) - NASM, GAS, FASM, etc.
- [Compilers](Uncategorized/Compilers_1.md) - GCC, Clang, and cross-compilers
- [Linkers](Development_Tools_&_Languages/Toolchain/Linkers_1.md) - LD and alternatives
- [IDEs](Uncategorized/IDEs.md) - Integrated development environments
- [Emulators](Development_Tools_&_Languages/Debugging/Emulators_1.md) - QEMU, Bochs, VirtualBox
- [Bootloaders](Booting_&_Firmware/Bootloaders/Bootloaders_1.md) - GRUB, Limine, custom bootloaders

### 🔌 Hardware
- [Buses](Uncategorized/Buses.md) - PCI, PCIe, USB, LPC
- [Common Devices](Uncategorized/Common_Devices.md) - Standard PC hardware
- [Input Devices](Hardware_&_Drivers/Input/) - PS/2, USB HID
- [Network Hardware](Hardware_&_Drivers/Network/) - NICs and protocols
- [Platforms](Uncategorized/Platforms.md) - x86 PCs, Raspberry Pi, etc.
- [Sound](Hardware_&_Drivers/Other_Hardware/Sound_1.md) - Audio hardware (AC97, HDA)
- [Storage](Hardware_&_Drivers/Storage/) - ATA, AHCI, NVMe
- [Video](Hardware_&_Drivers/Video/) - VGA, VBE, framebuffer

### 📖 OS Theory
- [Kernels](OS_Development_&_Theory/OS_Design/Kernels.md) - Monolithic, microkernel, hybrid
- [Memory Management](OS_Development_&_Theory/Memory_Management/Memory_Management.md) - Paging, segmentation, allocation
- [Processes and Threads](OS_Development_&_Theory/Processes_&_Threads/Processes_and_Threads.md) - Scheduling and concurrency
- [IPC](OS_Development_&_Theory/IPC/IPC.md) - Inter-process communication
- [Device Drivers](Uncategorized/Device_Driver_Interfaces.md) - Driver architecture
- [File Systems](OS_Development_&_Theory/Filesystems/File_Systems.md) - FAT, ext, NTFS, etc.
- [Networking](Hardware_&_Drivers/Network/Networking_1.md) - TCP/IP stack implementation
- [Text UI](Uncategorized/Text_UI.md) - Terminal and console
- [Graphical UI](Uncategorized/Graphical_UI.md) - GUI development
- [Security](Uncategorized/Security.md) - Security considerations
- [Licensing](Uncategorized/Licensing.md) - Open source licenses

## Getting Started

### For Beginners

1. Read the [Introduction](Uncategorized/Introduction.md) to understand OS development
2. Review [Prerequisites](Uncategorized/Prerequisites.md) for required knowledge
3. Follow the [Getting Started](Misc_&_Community/Tutorials/Getting_Started.md) tutorial
4. Join the [OSDev Forums](https://forum.osdev.org/) for community support

### Recommended Learning Path

1. **Setup** - Install a cross-compiler and QEMU
2. **Boot** - Learn about bootloaders and the boot process
3. **Protected Mode** - Enter 32-bit protected mode (x86)
4. **Kernel Basics** - Set up a basic kernel environment
5. **Memory** - Implement paging and memory management
6. **Interrupts** - Handle hardware and software interrupts
7. **Drivers** - Write drivers for keyboard, display, etc.
8. **Advanced** - Processes, filesystems, networking

## Usage

This repository is intended for:
- **Offline reference** - Browse wiki content without internet
- **Structured learning** - Follow organized topic hierarchies
- **Research** - Search and cross-reference OS development concepts
- **Teaching** - Use as curriculum material for OS courses

## Contributing

This is a mirror of the OSDev.org wiki. To contribute to the original content:
1. Create an account at [OSDev.org](https://wiki.osdev.org/)
2. Read the [community guidelines](https://forum.osdev.org/viewtopic.php?t=677)
3. Check the [Wish List](Uncategorized/Wish_List.md) for topics needing coverage
4. Edit articles directly on the wiki

## License

Content is licensed under the terms specified by OSDev.org. Refer to individual articles for licensing details.

- [Licensing Information](Uncategorized/Licensing.md)
- [Copyrights](Uncategorized/Copyrights.md)

## Community

- **Forums:** [forum.osdev.org](https://forum.osdev.org/)
- **Wiki:** [wiki.osdev.org](https://wiki.osdev.org/)
- **Chat:** Check forums for IRC/Discord links

## Statistics

- **Articles:** 735+ (as of June 2024)
- **Forum Posts:** 200,000+
- **Architecture Coverage:** x86, x86_64, ARM, MIPS, RISC-V
- **Topics:** Boot, Memory, Drivers, Filesystems, Networking, GUI

## Acknowledgments

This organized markdown collection is derived from the excellent work of the OSDev.org community. All content credit goes to the original wiki authors and contributors.

---

**Happy OS Developing!** 🚀
