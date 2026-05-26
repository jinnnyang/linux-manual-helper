---
title: "cgrp(3): LCG Group file Thread-Safe inferface - Linux man page"
source: "https://linux.die.net/man/3/cgrp"
---

# cgrp(3) - Linux man page

## Name

**Cgrp** - **LCG Gr** ou **p** file Thread-Safe inferface

## Synopsis

**#include <Cgrp.h>**

**struct group *Cgetgrnam(char *** *name* **);**

**struct group *Cgetgrgid(gid_t** *gid* **);**

## Errors

If the **Cthread** interface is chosen and activated, the errors value are in the **serrno** variable.

## Description

**Cgrp** is a common Thread-Safe API interface to get entries in the group file vs. **name** or **gid.**

## See Also

**serrno** , **getgrnam** , **getgrgid**

## Author

**LCG Grid Deployment** Team