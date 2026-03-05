---
title: "Intel Dual Band Wireless"
date: "9 July 2023, at 18:49."
---

This page provides basic documentation of the freebsd iwm driver, which supports the following WiFi + Bluetooth chipsets:

* Intel Dual Band Wireless 3160
* Intel Dual Band Wireless 3165
* Intel Dual Band Wireless 3168
* Intel Dual Band Wireless 7260
* Intel Dual Band Wireless 7265
* Intel Dual Band Wireless 8260
* Intel Dual Band Wireless 8265

These notes are meant to provide an overview of the driver, so developers may implement their own WiFi drivers for this chipset. The original source code will need to be used in conjunction with these notes in order to have all the details. The original source code can be found at: <https://github.com/freebsd/freebsd/tree/master/sys/dev/iwm>

## Contents

* [1 Registers](#registers)
* [2 Initialization Steps](#initialization-steps)
* [3 Scan Steps](#scan-steps)
* [4 Transmit Steps](#transmit-steps)
* [5 Firmware Transfers](#firmware-transfers)
* [6 TX/TFD Scheduler](#txtfd-scheduler)
* [7 TX Ring](#tx-ring)
  + [7.1 Command Headers](#command-headers)
* [8 RX Ring (256-byte aligned)](#rx-ring-256-byte-aligned)
* [9 RX Status Area (16-byte aligned)](#rx-status-area-16-byte-aligned)
* [10 RF Hardware switch kill functionality](#rf-hardware-switch-kill-functionality)
* [11 Notification Mechanism](#notification-mechanism)
* [12 Firmware Parsing](#firmware-parsing)
  + [12.1 uCode Format](#ucode-format)

## Registers

Lots of work seems to be handled by the firmware

```yaml
- 0x000 : CSR_HW_IF_CONFIG_REG	:
   - PREPARE = 0x08000000
   - NIC_READY = 0x00400000
```

```yaml
- 0x008 : CSR_INT:
   - Interrupt Status, same bits as CSR_INT_MASK
```

```yaml
- 0x010 : FH_INT_STS:
   - FH interrupt status
```

```yaml
- 0x00c : CSR_INT_MASK:
   - FW_ALIVE =    0x00000001
   - WAKEUP =      0x00000002
   - RX_CMD_RESP = 0x00000008
   - OVERHEAT =    0x00000020
   - HW_KILL =     0x00000040
   - FW_ERR =      0x02000000
   - TXQ_ADV =     0x04000000
   - FH_RX =       0x80000000
```

```yaml
- 0x020 : CSR_RESET:
   - SW_RESET =    0x00000080
```

```yaml
- 0x024 : CSR_GP_CNTRL:
   - HW_RF_KILL_SW = 0x08000000
```

```yaml
- 0x028 : 32-bit Hardware Revision Register, used to identify specific version:
   - 7000 Series Chips:
       - 31-16: Reserved
       - 15-4: Device type (see IWM_CSR_HW_REV_TYPE in if_iwmreg.h in freebsd)
       - 3-2: Revision step (A,B,C,D)
       - 1-0: Minor Revision number
       
   - 8000 Series Chips:
       - 31-16: Reserved
       - 15-4: Device type (see IWM_CSR_HW_REV_TYPE in if_iwmreg.h in freebsd)
       - 3-0: Revision step (A,B,C,D,...)
```

```yaml
- 0x088 : CSR_MBOX_SET_REG:
       - OS_ALIVE = 0x20
```

```yaml
- 0x0A8 : CSR_MAC_SHADOW_REG_CTRL
```markdown
## Initialization Steps

1. Start by making the NIC prepare for use by setting the PREPARE and NIC\_READY bits in CSR\_HW\_IF\_CONFIG\_REG, wait for NIC\_READY to read as set.

2. Signal that the OS is ready by setting the OS\_ALIVE bit in CSR\_MBOX\_SET\_REG

3. Start allocating the various DMA buffers

```yaml
       - A buffer for firmware transfers, 0x20000 byte region, 16-byte aligned
```

```yaml
       - A buffer for the tx scheduler, 1024-byte aligned
       - A 'keep warm' page (4096 bytes) for internal use by the device, 4096-byte aligned
       - An rx ring - 256-byte aligned
       - tx rings - 256 byte aligned
```

4. Startup the hardware (iwm\_start\_hw)

```yaml
   - Reset the device by setting the SW_RESET bit of CSR_RESET and waiting 10us
   - Setup and enable the associated HW_KILL interrupt.
```

5. Start the firmware (iwm\_run\_init\_mvm\_ucode)

```yaml
   - Stop if RF kill
   - Set iwm_wait_phy_db_entry to be called on notification of both IWM_INIT_COMPLETE_NOTIF and IWM_CALIB_RES_NOTIF_PHY_DB
       - Parses and stores some information regarding the PAPD (?) and TXP (?)
   - Load ucode and wait for the fw to report being alive (WIP, iwm_mvm_load_ucode_wait_alive)
       - Read the firmware (iwm_read_firmware)
           - Load firmware into driver memory
           - Parse firmware contents (WIP)
       - Set iwm_alive_fn to be called on notification of MVM_ALIVE
       - Start the firmware (WIP, iwm_start_fw)
           - Check if NIC_READY bit is set, if not, redo step 1
           - Clear interrupt flags, disable interrupts
           - Ensure rfkill handshake is clear
               - Set RFKILL bit in CSR_UCODE_DRV_GP1_CLR
               - Set CMD_BLOCKED bit in CSR_UCODE_DRV_GP1_CLR
           - Init the NIC (iwm_nic_init)
               - Configure NIC (WIP, iwm_mvm_nic_config)
                   - Get the radio information (currently from the firmware, as we haven't read the nvm yet) and configure the NIC's radios appropriately
               - Setup RX queues (WIP, iwm_nic_rx_init)
                   - Stop RX dma (iwm_pcie_rx_stop)
                   - Reset pointers
                   - Set physical address of RX ring
                   - Set physical address of RX status
                   - Enable RX DMA
                   - Set the RB count
               - Setup TX queues (WIP, iwm_nic_tx_init)
                   - Deactivate TX scheduler (write 0 to peripheral register, SCD_TXFACT)
                   - Set physical address of 'keep warm' page
                   - Set physical addresses of TX rings
                   - Set queues to auto-activate (set bit 18 of peripheral register, SCD_GP_CTRL)
               - Enable MAC shadow registers by writing 0x800fffff to CSR_MAC_SHADOW_REG_CTRL
```

```yaml
           - Disable all interrupts besides FH_TX
           - Ensure rfkill handshake is still clear
           - Load the firmware (WIP, iwm_pcie_load_given_ucode, iwm_pcie_load_given_ucode_8000)
               - For 7000 Series
                   - Load the cpu sections (iwm_pcie_load_cpu_sections)
                       - See 'Firmware Transfers' section for details.
                   - If dual CPU
                       - Write the CPU2 header address
                       - Load the cpu sections for cpu2 (WIP, iwm_pcie_load_cpu_sections)
                   - Re-enable interrupts
                   - Release the CPUs from reset (Set CSR_RESET to 0)
               - For 8000 Series
                   - 
       - Wait for MVM_ALIVE notification
       - Setup the tx scheduler (WIP, iwm_trans_pcie_fw_alive)
       - Configure firmware paging if necessary, based on the ucode information (WIP, iwm_save_fw_paging, iwm_send_paging_cmd)
   - Initialize nvm/eeprom (WIP, iwm_nvm_init)
       - Reads and parses EEPROM
   - Initialize Bluetooth config (WIP, iwm_send_bt_init_conf)
       - Sends Bluetooth initialization command
   - Get valid TX antennas (WIP, iwm_mvm_get_valid_tx_ant)
       - Part of the information obtained from the eeprom
   - Send valid TX antennas (WIP, iwm_send_tx_ant_cfg)
       - Sends a command with the previously obtained antenna configuration
   - Send physical config command to initialize ucode, and start callibrations (WIP, iwm_send_phy_cfg_cmd)
       - Sends PHY_CONFIGURATION command
   - Wait for init notification
       - Wait for callibration complete notification
```

6. Initialize the channel map (WIP, iwm\_init\_channel\_map)

```yaml
   - Parse nvm data to determine the supported channels and wifi bands supported by the device
```markdown
7. Attach the radiotap and register to the wifi stack (WIP, iwm\_radiotap\_attach)

## Scan Steps

1. If firmware reports UMAC scan support:

```
   Setup a scan command with the desired scan channels and send to the device
```

2. Otherwise, if firmware reports LMAC scan support:

```
   Setup a scan command with the desired scan channels and send to the device
```markdown
## Transmit Steps

Fill a tx command to send to the firmware, encrypting the frame if necessary

## Firmware Transfers

Firmware transfers are done via a separate DMA engine.
Sections are sent to it in chunks of 0x20000 bytes.

Target offsets over 0x40000 and under 0x57fff are treated as extended memory.

Target offset of 0xFFFFCCCC specifies the CPU1 and CPU2 separator section.
Target offset of 0xAAAABBBB specifies the paging separator section.

See iwm\_pcie\_load\_firmware\_chunk for more information on how to program the DMA engine.

## TX/TFD Scheduler

Each TX scheduler entry takes the following format:

```asm
struct tx_scheduler_entry {
   struct {
       uint16_t tx_cmd_byte_count : 12;
       uint16_t station_idx : 4;
   } tfd_queue[256 + 64];
}
```markdown
There are as many tx\_scheduler\_entry structures as queues (MAX\_QUEUES = 31).

Each TFD queue has a max size of 256 entries, freebsd driver adds 64 'BC\_DUP' entries too, reason unknown right now.

## TX Ring

There are 256 TX rings, each ring has the following structure:

```asm
struct tx_ring_entry {
   uint32_t lo_addr;
   uint16_t hi_addr : 4;
   uint16_t tx_buf_len : 12;
} PACKED
```

```makefile
lo_addr : lo component of the DMA buffer address
hi_addr : hi component of the DMA buffer address 
tx_buf_len : length of the DMA buffer
```

Additionally, each ring has a command buffer to submit commands to the firmware.

There are two command formats:

```asm
struct tx_cmd {
   struct cmd_hdr hdr;
   uint8_t data[320];
}
```

```asm
struct tx_cmd_wide {
   struct cmd_hdr_wide hdr;
   uint8_t data[316];
}
```markdown
### Command Headers

```asm
struct cmd_hdr {
   uint8_t opcode;
   uint8_t flags;
   uint8_t index;
   uint8_t queue_id;
}
```

```asm
struct cmd_hdr_wide {
   uint8_t opcode;
   uint8_t group_id;
   uint8_t index;
   uint8_t queue_id;
   uint16_t length;
   uint8_t rsv;
   uint8_t ver;
}
```markdown
## RX Ring (256-byte aligned)

There are up to 4096 RX rings (only power of two sizes supported), represented by an array of 32-bit addresses, each ring entry has a byte aligned 32-bit address pointing to an RX buffer. (RX\_BUFFER\_SIZE = 4096 or 8192 or 16384)

## RX Status Area (16-byte aligned)

This is a single region, that takes the following format:

```asm
struct rx_status {
   uint16_t closed_rb_num;
   uint16_t closed_frame_num;
   uint16_t finished_rb_num;
   uint16_t finished_frame_num;
   uint32_t rsv;
}
```

```
closed_rb_num [0:11] : the index of the reserve buffer that was last closed
closed_frame_num [0:11] : the index of the frame that was last closed
finished_rb_num [0:11] : the index of the current reserve buffer, to which the previous frame was written
finished_frame_num [0:11] : the index of the frame which was last transferred
```markdown
## RF Hardware switch kill functionality

Read CSR\_GP\_CNTRL, bit HW\_RF\_KILL\_SW to get the switch status,

```
   0 = RF kill is on, turn off radio
   1 = RF kill is off, can turn on radio
```markdown
## Notification Mechanism

Firmware related communications are all done via queues, the device responds by sending response commands via the rx ring. The freebsd driver queues these into a notification queue.

## Firmware Parsing

### uCode Format

```asm
#define UCODE_MAGIC 0x0a4c5749

struct ucode_hdr {
   uint32_t zr0;
   uint32_t magic;
   uint8_t name[64];
   uint32_t version;
   uint32_t build;
   uint64_t rsv;
   uint8_t data[0];
}
```

```asm
struct ucode_tlv {
   uint32_t type;
   uint32_t length;
   uint8_t data[0];
}
```

```cpp
enum ucode_tlv_type {
   UCODE_TLV_INVALID = 0,
   UCODE_TLV_INST = 1,
   UCODE_TLV_DATA = 2,
   UCODE_TLV_INIT = 3,
   UCODE_TLV_INIT_DATA = 4,
   UCODE_TLV_BOOT = 5,
   UCODE_TLV_PROBE_MAX_LEN = 6,
   UCODE_TLV_PAN = 7,
   UCODE_TLV_RUNT_EVTLOG_PTR = 8,
   UCODE_TLV_RUNT_EVTLOG_SIZE = 9,
   UCODE_TLV_RUNT_ERRLOG_PTR = 10,
   UCODE_TLV_INIT_EVTLOG_PTR = 11,
   UCODE_TLV_INIT_EVTLOG_SIZE = 12,
   UCODE_TLV_INIT_ERRLOG_PTR = 13,
   UCODE_TLV_ENHANCE_SENS_TBL = 14,
   UCODE_TLV_PHY_CALIBRATION_SIZE = 15,
   UCODE_TLV_WOWLAN_INST = 16,
   UCODE_TLV_WOWLAN_DATA = 17,
   UCODE_TLV_FLAGS = 18,
   UCODE_TLV_SEC_RT = 19,
   UCODE_TLV_SEC_INIT = 20,
   UCODE_TLV_SEC_WOWLAN = 21,
   UCODE_TLV_DEF_CALIB = 22,
   UCODE_TLV_PHY_SKU = 23,
   UCODE_TLV_SECURE_SEC_RT = 24,
   UCODE_TLV_SECURE_SEC_INIT = 25,
   UCODE_TLV_SECURE_SEC_WOWLAN = 26,
   UCODE_TLV_NUM_OF_CPU = 27,
   UCODE_TLV_CSCHEME = 28,
   UCODE_TLV_API_CHANGES_SET = 29,
   UCODE_TLV_ENABLED_CAPABILITIES = 30,
   UCODE_TLV_N_SCAN_CHANNELS = 31,
   UCODE_TLV_PAGING = 32,
   UCODE_TLV_SEC_RT_USNIFFER = 34,
   UCODE_TLV_SDIO_ADMA_ADDR = 35,
   UCODE_TLV_FW_VERSION = 36,
   UCODE_TLV_FW_DBG_DEST = 38,
   UCODE_TLV_FW_DBG_CONF = 39,
   UCODE_TLV_FW_DBG_TRIGGER = 40,
   UCODE_TLV_FW_GSCAN_CAPA = 50,
   UCODE_TLV_FW_MEM_SEG = 51,
}
```

Sample parsing code at <https://gitlab.com/hgoel0974/iwifi_fw_parser>

Retrieved from "<https://wiki.osdev.org/index.php?title=Intel_Dual_Band_Wireless&oldid=28037>"
