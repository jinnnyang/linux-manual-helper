---
title: system-install-packages(8) - Linux man page
source: "https://linux.die.net/man/8/system-install-packages"
---

# system-install-packages(8) - Linux man page

## Name

system-install-packages - Install or update a list of packages

## Synopsis

**system-install-packages PACKAGE...**

## Description

**system-install-packages** will attempt to install the list of packages provided on the command line. Any dependencies will be resolved using the system's configured repositories. **system-install-packages** will prompt for confirmation at each step to ensure you are comfortable with the proposed operations.

## See Also

```
pup (8) pirut (8) puplet (8) yum (8) system-cdinstall-helper (8)
```