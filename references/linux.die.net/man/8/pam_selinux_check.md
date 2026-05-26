---
title: "pam_selinux_check(8): test pam_selinux_check - Linux man page"
source: "https://linux.die.net/man/8/pam_selinux_check"
---

# pam_selinux_check(8) - Linux man page

## Name

pam_selinux_check - login program to test pam_selinux_check

## Synopsis

**pam_selinux_check [user]**

## Description

With no arguments, **pam_selinux_check** will prompt for user

## Options

target_user
: The user to login as.

## Diagnostics

You must setup a /etc/pam.d/pam_selinux_check file, in order for the check to work.

When checking if a selinux is valid, **pam_selinux_check** returns an exit code of 0 for success and > 0 on error:

```
1: Authentication failure
```

## See Also

***[pam_selinux](https://linux.die.net/man/8/pam_selinux)** (8)*

## Bugs

Let's hope not, but if you find any, please email the author.

## Author

Dan Walsh <[dwalsh@redhat.com](mailto:dwalsh@redhat.com)>