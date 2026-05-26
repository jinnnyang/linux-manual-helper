---
title: "umask(2): set file mode creation mask - Linux man page"
source: "https://linux.die.net/man/2/umask"
---

# umask(2) - Linux man page

## Name

umask - set file mode creation mask

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include <[sys/stat.h](https://linux.die.net/include/sys/stat.h)>**

**mode_t umask(mode_t** *mask* **);**

## Description

**umask** () sets the calling process's file mode creation mask (umask) to *mask* & 0777 (i.e., only the file permission bits of *mask* are used), and returns the previous value of the mask.

The umask is used by ***[open](https://linux.die.net/man/2/open)** (2)* , ***[mkdir](https://linux.die.net/man/2/mkdir)** (2)* , and other system calls that create files to modify the permissions placed on newly created files or directories. Specifically, permissions in the umask are turned off from the *mode* argument to ***[open](https://linux.die.net/man/2/open)** (2)* and ***[mkdir](https://linux.die.net/man/2/mkdir)** (2)* .

The constants that should be used to specify *mask* are described under ***[stat](https://linux.die.net/man/2/stat)** (2)* .

The typical default value for the process umask is *S_IWGRP | S_IWOTH* (octal 022). In the usual case where the *mode* argument to ***[open](https://linux.die.net/man/2/open)** (2)* is specified as:

```
S_IRUSR | S_IWUSR | S_IRGRP | S_IWGRP | S_IROTH | S_IWOTH
```

(octal 0666) when creating a new file, the permissions on the resulting file will be:

```
S_IRUSR | S_IWUSR | S_IRGRP | S_IROTH
```

(because 0666 & ~022 = 0644; i.e., rw-r--r--).

## Return Value

This system call always succeeds and the previous value of the mask is returned.

## Conforming to

SVr4, 4.3BSD, POSIX.1-2001.

## Notes

A child process created via ***[fork](https://linux.die.net/man/2/fork)** (2)* inherits its parent's umask. The umask is left unchanged by ***[execve](https://linux.die.net/man/2/execve)** (2)* .

The umask setting also affects the permissions assigned to POSIX IPC objects ( ***[mq_open](https://linux.die.net/man/3/mq_open)** (3)* , ***[sem_open](https://linux.die.net/man/3/sem_open)** (3)* , ***[shm_open](https://linux.die.net/man/3/shm_open)** (3)* ), FIFOs ( ***[mkfifo](https://linux.die.net/man/3/mkfifo)** (3)* ), and UNIX domain sockets ( ***[unix](https://linux.die.net/man/7/unix)** (7)* ) created by the process. The umask does not affect the permissions assigned to System V IPC objects created by the process (using ***[msgget](https://linux.die.net/man/2/msgget)** (2)* , ***[semget](https://linux.die.net/man/2/semget)** (2)* , ***[shmget](https://linux.die.net/man/2/shmget)** (2)* ).

## See Also

***[chmod](https://linux.die.net/man/2/chmod)** (2)* , ***[mkdir](https://linux.die.net/man/2/mkdir)** (2)* , ***[open](https://linux.die.net/man/2/open)** (2)* , ***[stat](https://linux.die.net/man/2/stat)** (2)*

## Referenced By

**[acl](https://linux.die.net/man/5/acl)** (5), **[ash](https://linux.die.net/man/1/ash)** (1), **[batch](https://linux.die.net/man/1/batch)** (1), **[clone](https://linux.die.net/man/2/clone)** (2), **[csh](https://linux.die.net/man/1/csh)** (1), **[dash](https://linux.die.net/man/1/dash)** (1), **[dkim-filter.conf](https://linux.die.net/man/5/dkim-filter.conf)** (5), **[fopen](https://linux.die.net/man/3/fopen)** (3), **[getumask](https://linux.die.net/man/3/getumask)** (3), **[git-archive](https://linux.die.net/man/1/git-archive)** (1), **[git-config](https://linux.die.net/man/1/git-config)** (1), **[git-init](https://linux.die.net/man/1/git-init)** (1), **[git-tar-tree](https://linux.die.net/man/1/git-tar-tree)** (1), **[guestfish](https://linux.die.net/man/1/guestfish)** (1), **[guestfs](https://linux.die.net/man/3/guestfs)** (3), **[init](https://linux.die.net/man/5/init)** (5), **[ksh](https://linux.die.net/man/1/ksh)** (1), **[ksh93](https://linux.die.net/man/1/ksh93)** (1), **[lvm.conf](https://linux.die.net/man/5/lvm.conf)** (5), **[mknod](https://linux.die.net/man/2/mknod)** (2), **[mksh](https://linux.die.net/man/1/mksh)** (1), **[mkstemp](https://linux.die.net/man/3/mkstemp)** (3), **[opendkim.conf](https://linux.die.net/man/5/opendkim.conf)** (5), **[perlfunc](https://linux.die.net/man/1/perlfunc)** (1), **[pthreads](https://linux.die.net/man/7/pthreads)** (7), **[rcp](https://linux.die.net/man/1/rcp)** (1), **[setmode](https://linux.die.net/man/3/setmode)** (3), **[sftp-server](https://linux.die.net/man/8/sftp-server)** (8), **[spu_create](https://linux.die.net/man/2/spu_create)** (2), **[star](https://linux.die.net/man/1/star)** (1), **[tftpd](https://linux.die.net/man/8/tftpd)** (8), **[unshare](https://linux.die.net/man/2/unshare)** (2), **[xs](https://linux.die.net/man/1/xs)** (1), **[zshmodules](https://linux.die.net/man/1/zshmodules)** (1)