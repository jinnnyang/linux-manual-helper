---
title: setenforce(8) - Linux man page
source: "https://linux.die.net/man/8/setenforce"
---

# setenforce(8) - Linux man page

## Name

setenforce - modify the mode SELinux is running in.

## Synopsis

**setenforce [ Enforcing | Permissive | 1 | 0 ]**

## Description

Use Enforcing or 1 to put SELinux in enforcing mode. Use Permissive or 0 to put SELinux in permissive mode. You need to modify */etc/grub.conf* or */etc/selinux/config* to disable SELinux.

## Author

Dan Walsh, <[dwalsh@redhat.com](mailto:dwalsh@redhat.com)>

## See Also

***[selinux](https://linux.die.net/man/8/selinux)** (8)* , ***[getenforce](https://linux.die.net/man/8/getenforce)** (8)* , ***[selinuxenabled](https://linux.die.net/man/8/selinuxenabled)** (8)*

## Files

/etc/grub.conf, /etc/selinux/config