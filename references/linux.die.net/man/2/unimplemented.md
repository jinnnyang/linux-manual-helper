---
title: "unimplemented(2): unimplemented system calls - Linux man page"
source: "https://linux.die.net/man/2/unimplemented"
---

# unimplemented(2) - Linux man page

## Name

afs_syscall, break, fattach, fdetach, ftime, getmsg, getpmsg, gtty, isastream, lock, madvise1, mpx, prof, profil, putmsg, putpmsg, security, stty, tuxcall, ulimit, vserver - unimplemented system calls

## Synopsis

Unimplemented system calls.

## Description

These system calls are not implemented in the Linux kernel.

## Return Value

These system calls always return -1 and set *errno* to **ENOSYS** .

## Notes

Note that ***[ftime](https://linux.die.net/man/3/ftime)** (3)* , ***[profil](https://linux.die.net/man/3/profil)** (3)* and ***[ulimit](https://linux.die.net/man/3/ulimit)** (3)* are implemented as library functions.

Some system calls, like ***[alloc_hugepages](https://linux.die.net/man/2/alloc_hugepages)** (2)* , ***[free_hugepages](https://linux.die.net/man/2/free_hugepages)** (2)* , ***[ioperm](https://linux.die.net/man/2/ioperm)** (2)* , ***[iopl](https://linux.die.net/man/2/iopl)** (2)* , and ***[vm86](https://linux.die.net/man/2/vm86)** (2)* only exist on certain architectures.

Some system calls, like ***[ipc](https://linux.die.net/man/2/ipc)** (2)* , ***[create_module](https://linux.die.net/man/2/create_module)** (2)* , ***[init_module](https://linux.die.net/man/2/init_module)** (2)* , and ***[delete_module](https://linux.die.net/man/2/delete_module)** (2)* only exist when the Linux kernel was built with support for them.

## See Also

***[syscalls](https://linux.die.net/man/2/syscalls)** (2)*

## Referenced By

**[obsolete](https://linux.die.net/man/2/obsolete)** (2), **[undocumented](https://linux.die.net/man/2/undocumented)** (2)