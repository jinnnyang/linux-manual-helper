---
title: pam_misc_drop_env(3) - Linux man page
source: "https://linux.die.net/man/3/pam_misc_drop_env"
---

# pam_misc_drop_env(3) - Linux man page

## Name

pam_misc_drop_env - liberating a locally saved environment

## Synopsis

```
#include <security/pam_misc.h>
```

**int pam_misc_drop_env(char **** *env* **);**

## Description

This function is defined to complement the **[pam_getenvlist](https://linux.die.net/man/3/pam_getenvlist)** (3) function. It liberates the memory associated with *env* , *overwriting* with *0* all memory before **free()** ing it.

## See Also

**[pam_getenvlist](https://linux.die.net/man/3/pam_getenvlist)** (3), **[pam](https://linux.die.net/man/8/pam)** (8)

## Standards

The **pam_misc_drop_env** function is part of the **libpam_misc** Library and not defined in any standard.