---
title: migrate_pages(2) - Linux man page
source: "https://linux.die.net/man/2/migrate_pages"
---

# migrate_pages(2) - Linux man page

## Name

migrate_pages - move all pages in a process to another set of nodes

## Synopsis

```
#include <numaif.h>
long migrate_pages(int pid, unsigned long maxnode,                   const
unsigned long *old_nodes,                   const unsigned long *new_nodes);
```

Link with *-lnuma* .

## Description

**migrate_pages** () attempts to move all pages of the process *pid* that are in memory nodes *old_nodes* to the memory nodes in *new_nodes* . Pages not located in any node in *old_nodes* will not be migrated. As far as possible, the kernel maintains the relative topology relationship inside *old_nodes* during the migration to *new_nodes* .

The *old_nodes* and *new_nodes* arguments are pointers to bit masks of node numbers, with up to *maxnode* bits in each mask. These masks are maintained as arrays of unsigned *long* integers (in the last *long* integer, the bits beyond those specified by *maxnode* are ignored). The *maxnode* argument is the maximum node number in the bit mask plus one (this is the same as in ***[mbind](https://linux.die.net/man/2/mbind)** (2)* , but different from ***[select](https://linux.die.net/man/2/select)** (2)* ).

The *pid* argument is the ID of the process whose pages are to be moved. To move pages in another process, the caller must be privileged ( **CAP_SYS_NICE** ) or the real or effective user ID of the calling process must match the real or saved-set user ID of the target process. If *pid* is 0, then **migrate_pages** () moves pages of the calling process.

Pages shared with another process will only be moved if the initiating process has the **CAP_SYS_NICE** privilege.

## Return Value

On success **migrate_pages** () returns the number of pages that could not be moved (i.e., a return of zero means that all pages were successfully moved). On error, it returns -1, and sets *errno* to indicate the error.

## Errors

**EPERM**
: Insufficient privilege ( **CAP_SYS_NICE** ) to move pages of the process specified by *pid* , or insufficient privilege ( **CAP_SYS_NICE** ) to access the specified target nodes.

**ESRCH**
: No process matching *pid* could be found.

## Versions

The **migrate_pages** () system call first appeared on Linux in version 2.6.16.

## Conforming to

This system call is Linux-specific.

## Notes

For information on library support, see ***[numa](https://linux.die.net/man/7/numa)** (7)* .

Use ***[get_mempolicy](https://linux.die.net/man/2/get_mempolicy)** (2)* with the **MPOL_F_MEMS_ALLOWED** flag to obtain the set of nodes that are allowed by the calling process's cpuset. Note that this information is subject to change at any time by manual or automatic reconfiguration of the cpuset.

Use of **migrate_pages** () may result in pages whose location (node) violates the memory policy established for the specified addresses (see ***[mbind](https://linux.die.net/man/2/mbind)** (2)* ) and/or the specified process (see ***[set_mempolicy](https://linux.die.net/man/2/set_mempolicy)** (2)* ). That is, memory policy does not constrain the destination nodes used by **migrate_pages** ().

The *<numaif.h>* header is not included with glibc, but requires installing *libnuma-devel* or a similar package.

## See Also

***[get_mempolicy](https://linux.die.net/man/2/get_mempolicy)** (2)* , ***[mbind](https://linux.die.net/man/2/mbind)** (2)* , ***[set_mempolicy](https://linux.die.net/man/2/set_mempolicy)** (2)* , ***[numa](https://linux.die.net/man/3/numa)** (3)* , ***[numa_maps](https://linux.die.net/man/5/numa_maps)** (5)* , ***[cpuset](https://linux.die.net/man/7/cpuset)** (7)* , ***[numa](https://linux.die.net/man/7/numa)** (7)* , ***[migratepages](https://linux.die.net/man/8/migratepages)** (8)* , ***numa_stat** (8)*

*Documentation/vm/page_migration* in the Linux kernel source tree

## Referenced By

**[capabilities](https://linux.die.net/man/7/capabilities)** (7), **[swapoff](https://linux.die.net/man/2/swapoff)** (2)