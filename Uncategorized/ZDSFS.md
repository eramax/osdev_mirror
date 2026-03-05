---
title: "ZDSFS"
date: "9 July 2023, at 17:58."
---

| [Filesystems](../OS_Development_&_Theory/Filesystems/File_Systems.md "File Systems") |
| --- |
| Virtual Filesystems |
| [VFS](../OS_Development_&_Theory/Filesystems/VFS.md "VFS") |
| Disk Filesystems |
| [FAT](../OS_Development_&_Theory/Filesystems/FAT.md "FAT") [12](FAT12.md "FAT12")/[16](FAT16.md "FAT16")/[32](FAT32.md "FAT32"), [VFAT](VFAT.md "VFAT"), [ExFAT](../OS_Development_&_Theory/Filesystems/ExFAT.md "ExFAT")  [Ext 2](../OS_Development_&_Theory/Filesystems/Ext2.md "Ext2")/[3](../OS_Development_&_Theory/Filesystems/Ext3.md "Ext3")/[4](../OS_Development_&_Theory/Filesystems/Ext4.md "Ext4")  [LEAN](LEAN.md "LEAN")  [HPFS](HPFS.md "HPFS")  [NTFS](../OS_Development_&_Theory/Filesystems/NTFS.md "NTFS")  [HFS](../OS_Development_&_Theory/Filesystems/HFS.md "HFS")  [HFS+](HFS+.md "HFS+")  [MFS](MFS.md "MFS")  [ReiserFS](ReiserFS.md "ReiserFS")  [FFS (Amiga)](FFS_(Amiga).md "FFS (Amiga)")  [FFS (BSD)](FFS_(BSD).md "FFS (BSD)")/[UFS](UFS.md "UFS")  [BeFS](BeFS.md "BeFS")  [BFS](BFS.md "BFS")  [XFS](XFS.md "XFS")  [SFS](SFS.md "SFS")  ZDSFS  [ZFS](../OS_Development_&_Theory/Filesystems/ZFS.md "ZFS")  [USTAR](USTAR.md "USTAR") |
| CD/DVD Filesystems |
| [ISO 9660](../OS_Development_&_Theory/Filesystems/ISO_9660.md "ISO 9660")  [Joliet](Joliet.md "Joliet")  [UDF](../OS_Development_&_Theory/Filesystems/UDF.md "UDF") |
| [Network Filesystems](../OS_Development_&_Theory/Filesystems/Network_Filesystems.md "Category:Network Filesystems") |
| [NFS](NFS.md "NFS")  [RFS](RFS.md "RFS")  [AFS](AFS.md "AFS") |
| Flash Filesystems |
| [JFFS2](../OS_Development_&_Theory/Filesystems/JFFS2.md "JFFS2")  [YAFFS](YAFFS.md "YAFFS") |

**ZDSFS** is the normal filesystem used on virtually all [DASD](https://wiki.osdev.org/index.php?title=DASD&action=edit&redlink=1 "DASD (page does not exist)") disks.

## Contents

* [1 VTOC](#vtoc)
* [2 Format 1 DSCB](#format-1-dscb)
* [3 See also](#see-also)
  + [3.1 Source code](#source-code)
  + [3.2 External links](#external-links)

## VTOC

The filesystem uses DSCBs to hold the information of all files in the VTOC table (Volume's Table Of Contents). This table is found after the DASD's IPL which usually means the VTOC is at record 3, cylinder 0 and head 0.

To find the sequence of format 1 entries the OS has to read 0, 0, 3. Place the first 20 bytes into a buffer then obtain the location of the format 1 DSCBs:

```cpp
void GetCHRFromVTOC(void *buffer) {
    uint16_t cyl, head;
    uint8_t rec;

    memcpy(&cyl, buffer + 15, 2); /* 15-16 */
    memcpy(&head, buffer + 17, 2); /* 17-18 */
    memcpy(&rec, buffer + 19, 1); /* 19-19 */
    return;
}
```markdown
## Format 1 DSCB

| Name | Size | Usage |
| --- | --- | --- |
| DS1NAM | 44 | Name of dataset |
| DS1FMTID | 1 | Format Id |
| UNUSED | 80 |  |
| EXT\_TYPE | 1 |  |
| SEQUENCE\_NUMBER | 1 |  |
| START\_CC | 2 | Starting cylinder |
| START\_HH | 2 | Starting head |
| END\_CC | 2 | Ending cylinder |
| END\_HH | 2 | Ending head |

This entry describes a dataset (file) general information, including location and name. This is generally what most people will search for.

The entries are ordered in a chain-like structure, where a formatId=0 entry denotes the end of said chain.

```cpp
// NOTE: This code assumes EBCDIC is being used
void CheckDSCB(struct DSCB1 *dscb, const char *name) {
    if(dscb1.ds1fmtid == '1') {
        dscb1.ds1fmtid = ' ';
        if(!memcmp(&dscb1.ds1dsnam, name, strlen(name))) {
            // Dataset found
            cyl = dscb1.start_cc;
            head = dscb1.start_hh;
            rec = 1;

            kprintf("DATASET %s @ CYL=%i,HEAD=%i,RECORD=%i\n", name, (int)cyl, (int)head, (int)rec);

            // The kernel now should use Cyl, Head and the Rec locations provided to read the dataset
            kpanic("TODO: Use cyl, head and rec to read the file\n");
        }
    } else if(dscb1.ds1dsnam[0] == '\0') {
        // Not found
        kpanic("Could not find file %s!", name);
    }
}
```

Finding the files is just a matter of reading records until reaching the end of the head, then incrementing heads and after reading the last head in the cylinder, incrementing cylinders. This also has to be done for reading files.

This is mostly specific to DASD devices but it's provided for clarity.

```cpp
// NOTE: This code assumes EBCDIC is being used
void FindFile(const char *name) {
    while(errcnt < 4) {
        r = DasdReadCHR(hdl, &cyl, &head, &rec, &dscb1, sizeof(dscb1));
        if(r < 0) {
            ++errcnt;
            if(errcnt == 1) {
                // If we have an error reading this record skip to the next
                ++rec;
            } else if(errcnt == 2) {
                // Next record failed?, now we need to change heads
                rec = 1;
                ++head;
            } else if(errcnt == 3) {
                // Switch cylinders if we can't read new heads either
                rec = 1;
                head = 0;
                ++cyl;
            }
            continue;
        }

        errcnt = 0;
        if(r >= (int)sizeof(dscb1)) {
            CheckDSCB(&dscb1, name);
        }

        // Go to next record
        ++rec;
    }
}
```

## See also

### Source code

* <https://sourceforge.net/p/pdos/gitcode/ci/master/tree/s370/pdosutil.c#l25> Find a file from ZDSFS

### External links

* <https://www.ibm.com/docs/en/zos/2.3.0?topic=components-data-set-control-block-dscb-types> DSCB types
* <https://www.ibm.com/docs/en/zos/2.3.0?topic=dscbs-how-found> Obtaining format 1 entries

Retrieved from "<https://wiki.osdev.org/index.php?title=ZDSFS&oldid=28011>"
