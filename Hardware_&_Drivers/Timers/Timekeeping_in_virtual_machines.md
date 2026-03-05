---
title: "Timekeeping in virtual machines"
date: "16 November 2025, at 02:02."
---

There are several ways to keep track of time in a VM, but they're either very slow (e.g. HPET) or do not work correctly if the VM is migrated (e.g. TSC).

To work around this, VMs such as QEMU/KVM provide several ways keep track of time whilst sacrificing little performance.

## Contents

* [1 KVM\_HC\_CLOCK\_PAIRING](Timekeeping_in_virtual_machines.md)
* [2 pvclock](Timekeeping_in_virtual_machines.md)
* [3 Hyper-V TSC page](Timekeeping_in_virtual_machines.md)
* [4 See also](Timekeeping_in_virtual_machines.md)
  + [4.1 References](Timekeeping_in_virtual_machines.md)

## KVM\_HC\_CLOCK\_PAIRING

This hypercall is used to get the parameters to calculate a host's clock (KVM\_CLOCK\_PAIRING\_WALLCLOCK for CLOCK\_REALTIME).

The host copies the following structure to a physical address given by the guest:

```
struct kvm_clock_pairing {
    s64 sec;
    s64 nsec;
    u64 tsc;
    u32 flags;
    u32 pad[9];
};
```

A hypercall is performed with the `vmcall` instruction. On KVM, RBX, RCX, RDX and RSI are used for arguments, RAX as the hypercall number and as the return value. No other registers are clobbered (unless explicitly noted).

For example, calling KVM\_HC\_CLOCK\_PAIRING can be done as follows on x86\_64:

```
; rdi: physical address to copy structure to
; rsi: clock type (KVM_CLOCK_PAIRING_WALLCLOCK = 0)
kvm_hc_clock_pairing:
    mov eax, 9   ; KVM_HC_CLOCK_PAIRING
    mov rbx, rdi
    mov rcx, rsi
    vmcall
    ret
```

## pvclock

pvclock is a simple protocol and the fastest way to properly track system time in a VM.

To use it, write a 64-bit 4-byte aligned physical address with bit 0 set to 1 to MSR\_KVM\_SYSTEM\_TIME\_NEW (`0x4b564d01`).
The presence of this MSR is indicated by bit 3 in EAX from leaf 0x4000\_0001 of CPUID.

The host will write the following structure to this address:

```
struct pvclock_vcpu_time_info {
    u32 version;
    u32 pad0;
    u64 tsc_timestamp;
    u64 system_time;
    u32 tsc_to_system_mul;
    s8 tsc_shift;
    u8 flags;
    u8 pad[2];
};
```

The host will automatically update this structure when necessary (e.g. when finishing a migration).

The system time **in nanoseconds** is calculated as such:

```
time = rdtsc() - tsc_timestamp
if (tsc_shift >= 0)
    time <<= tsc_shift;
else
    time >>= -tsc_shift;
time = (time * tsc_to_system_mul) >> 32
time = time + system_time
```

The version field is used to detect when the structure has been / is being updated.
If the version is odd an update is in progress and the guest must not read the other fields yet.

## Hyper-V TSC page

```
struct ms_hyperv_tsc_page {
    volatile u32 tsc_sequence;
    u32 reserved1;
    volatile u64 tsc_scale;
    volatile s64 tsc_offset;
    u64 reserved2[509];
};
```

## See also

### References

* [Linux KVM Hypercall](https://docs.kernel.org/virt/kvm/x86/hypercalls.html)
* [KVM-specific MSRs](https://docs.kernel.org/virt/kvm/x86/msr.html)
* [An introduction to timekeeping in Linux VMs](https://opensource.com/article/17/6/timekeeping-linux-vms)

Retrieved from "<https://wiki.osdev.org/index.php?title=Timekeeping_in_virtual_machines&oldid=29763>"
