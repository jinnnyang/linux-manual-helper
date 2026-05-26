---
title: "chroot(2): change root directory - Linux man page"
source: "https://linux.die.net/man/2/chroot"
---

# chroot(2) - Linux man page

## Name

chroot - change root directory

## Synopsis

**#include <[unistd.h](https://linux.die.net/include/unistd.h)>**

**int chroot(const char *** *path* **);**

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**chroot** ():
: Since glibc 2.2.2:
: 
  ```
  _BSD_SOURCE ||
      (_XOPEN_SOURCE >= 500 ||
          _XOPEN_SOURCE && _XOPEN_SOURCE_EXTENDED) &&
      !(_POSIX_C_SOURCE >= 200112L || _XOPEN_SOURCE >= 600)
  ```
  
  Before glibc 2.2.2: none

## Description

**chroot** () changes the root directory of the calling process to that specified in *path* . This directory will be used for pathnames beginning with */* . The root directory is inherited by all children of the calling process.

Only a privileged process (Linux: one with the **CAP_SYS_CHROOT** capability) may call **chroot** ().

This call changes an ingredient in the pathname resolution process and does nothing else.

This call does not change the current working directory, so that after the call ' *.* ' can be outside the tree rooted at ' */* '. In particular, the superuser can escape from a "chroot jail" by doing:

```
mkdir foo; chroot foo; cd ..
```

This call does not close open file descriptors, and such file descriptors may allow access to files outside the chroot tree.

## Return Value

On success, zero is returned. On error, -1 is returned, and *errno* is set appropriately.

## Errors

Depending on the file system, other errors can be returned. The more general errors are listed below:

**EACCES**

Search permission is denied on a component of the path prefix. (See also **[path_resolution](https://linux.die.net/man/7/path_resolution)** (7).)

**EFAULT**

*path* points outside your accessible address space.

**EIO**

An I/O error occurred.

**ELOOP**

Too many symbolic links were encountered in resolving *path* .
**ENAMETOOLONG**
: *path* is too long.

**ENOENT**

The file does not exist.

**ENOMEM**

Insufficient kernel memory was available.
**ENOTDIR**
: A component of *path* is not a directory.

**EPERM**

The caller has insufficient privilege.

## Conforming To

SVr4, 4.4BSD, SUSv2 (marked LEGACY). This function is not part of POSIX.1-2001.

## Notes

A child process created via **[fork](https://linux.die.net/man/2/fork)** (2) inherits its parent's root directory. The root directory is left unchanged by **[execve](https://linux.die.net/man/2/execve)** (2).

FreeBSD has a stronger **jail** () system call.

## See Also

**[chdir](https://linux.die.net/man/2/chdir)** (2), **[path_resolution](https://linux.die.net/man/7/path_resolution)** (7)

## Referenced By

**[avahi-autoipd](https://linux.die.net/man/8/avahi-autoipd)** (8), **[avahi-daemon](https://linux.die.net/man/8/avahi-daemon)** (8), **[avahi-daemon.conf](https://linux.die.net/man/5/avahi-daemon.conf)** (5), **[capabilities](https://linux.die.net/man/7/capabilities)** (7), **[capsh](https://linux.die.net/man/1/capsh)** (1), **[chroot](https://linux.die.net/man/1/chroot)** (1), **[clone](https://linux.die.net/man/2/clone)** (2), **[dchroot](https://linux.die.net/man/1/dchroot)** (1), **[dpkg](https://linux.die.net/man/1/dpkg)** (1), **[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_chroot](https://linux.die.net/man/3/explain_chroot)** (3), **[explain_chroot_or_die](https://linux.die.net/man/3/explain_chroot_or_die)** (3), **[fakechroot](https://linux.die.net/man/1/fakechroot)** (1), **[ftpd](https://linux.die.net/man/8/ftpd)** (8), **[ftpshut](https://linux.die.net/man/8/ftpshut)** (8), **[gsisshd](https://linux.die.net/man/8/gsisshd)** (8), **[gsisshd_config](https://linux.die.net/man/5/gsisshd_config)** (5), **[jailkit](https://linux.die.net/man/8/jailkit)** (8), **[jk_addjailuser](https://linux.die.net/man/8/jk_addjailuser)** (8), **[jk_check](https://linux.die.net/man/8/jk_check)** (8), **[jk_chrootlaunch](https://linux.die.net/man/8/jk_chrootlaunch)** (8), **[jk_chrootsh](https://linux.die.net/man/8/jk_chrootsh)** (8), **[jk_cp](https://linux.die.net/man/8/jk_cp)** (8), **[jk_init](https://linux.die.net/man/8/jk_init)** (8), **[jk_jailuser](https://linux.die.net/man/8/jk_jailuser)** (8), **[jk_list](https://linux.die.net/man/8/jk_list)** (8), **[jk_lsh](https://linux.die.net/man/8/jk_lsh)** (8), **[jk_procmailwrapper](https://linux.die.net/man/8/jk_procmailwrapper)** (8), **[jk_socketd](https://linux.die.net/man/8/jk_socketd)** (8), **[jk_uchroot](https://linux.die.net/man/8/jk_uchroot)** (8), **[jk_update](https://linux.die.net/man/8/jk_update)** (8), **[lwresd](https://linux.die.net/man/8/lwresd)** (8), **[mount](https://linux.die.net/man/2/mount)** (2), **[named](https://linux.die.net/man/8/named)** (8), **[nutupsdrv](https://linux.die.net/man/8/nutupsdrv)** (8), **[op](https://linux.die.net/man/1/op)** (1), **[opendkim.conf](https://linux.die.net/man/5/opendkim.conf)** (5), **[path_resolution](https://linux.die.net/man/2/path_resolution)** (2), **[pivot_root](https://linux.die.net/man/2/pivot_root)** (2), **[proc](https://linux.die.net/man/5/proc)** (5), **[pthreads](https://linux.die.net/man/7/pthreads)** (7), **[pure-ftpd](https://linux.die.net/man/8/pure-ftpd)** (8), **[racoon.conf](https://linux.die.net/man/5/racoon.conf)** (5), **[rpm](https://linux.die.net/man/8/rpm)** (8), **[rpmbuild](https://linux.die.net/man/8/rpmbuild)** (8), **[rssh](https://linux.die.net/man/1/rssh)** (1), **[rssh.conf](https://linux.die.net/man/5/rssh.conf)** (5), **[schroot](https://linux.die.net/man/1/schroot)** (1), **[scponly](https://linux.die.net/man/8/scponly)** (8), **[slapd](https://linux.die.net/man/8/slapd)** (8), **[sshd](https://linux.die.net/man/8/sshd)** (8), **[sshd_config](https://linux.die.net/man/5/sshd_config)** (5), **[switch_root](https://linux.die.net/man/8/switch_root)** (8), **[system](https://linux.die.net/man/3/system)** (3), **[unbound.conf](https://linux.die.net/man/5/unbound.conf)** (5), **[unshare](https://linux.die.net/man/2/unshare)** (2), **[ups.conf](https://linux.die.net/man/5/ups.conf)** (5), **[upsd](https://linux.die.net/man/8/upsd)** (8), **[upsdrvctl](https://linux.die.net/man/8/upsdrvctl)** (8)