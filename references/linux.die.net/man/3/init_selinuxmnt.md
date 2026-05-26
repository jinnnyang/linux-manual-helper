---
title: init_selinuxmnt(3) - Linux man page
source: "https://linux.die.net/man/3/init_selinuxmnt"
---

# init_selinuxmnt(3) - Linux man page

## Name

init_selinuxmnt - initialize the global variable selinux_mnt.

## Synopsis

**static void init_selinuxmnt(void);**

**static void fini_selinuxmnt(void);**

**void set_selinuxmnt(char *** *mnt* **);**

## Description

**init_selinuxmnt** initializes the global variable selinux_mnt to the selinuxfs mountpoint.

**fini_selinuxmnt** deinitializes the global variable selinux_mnt that stores the selinuxfs mountpoint.

**set_selinuxmnt** changes the selinuxfs mountpoint to *mnt.*

## Author

This manual page has been written by Guido Trentalancia <[guido@trentalancia.com](mailto:guido@trentalancia.com)>

## See Also

***[selinux](https://linux.die.net/man/8/selinux)** (8)* ,