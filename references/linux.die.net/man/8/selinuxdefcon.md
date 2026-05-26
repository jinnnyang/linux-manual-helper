---
title: selinuxdefcon(8) - Linux man page
source: "https://linux.die.net/man/8/selinuxdefcon"
---

# selinuxdefcon(8) - Linux man page

## Name

selinuxdefcon - report default SELinux context for user

## Synopsis

**selinuxdefcon [-l level] user fromcon**

## Description

**selinuxdefcon** reports the default context

for the specified user from the specified context

**-l level** mcs/mls level

## Example

# selinuxdefcon jsmith system_u:system_r:sshd_t:s0

unconfined_u:unconfined_r:unconfined_t:s0-s0:c0.c1023

## Author

This manual page was written by Dan Walsh <[dwalsh@redhat.com](mailto:dwalsh@redhat.com)>.

## See Also

***secon** (8)* , ***[selinuxconlist](https://linux.die.net/man/8/selinuxconlist)** (8)*