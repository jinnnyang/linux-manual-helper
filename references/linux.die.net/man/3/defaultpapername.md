---
title: defaultpapername(3) - Linux man page
source: "https://linux.die.net/man/3/defaultpapername"
---

# defaultpapername(3) - Linux man page

## Name

systempapername, defaultpapername, systempapersizefile, defaultpapersizefile - return names for managing system paper information

## Synopsys

```
#include <paper.h>
const char* systempapername(void)const char* defaultpapername(void)
const char* systempapersizefile(void)const char* defaultpapersizefile(void)
```

## Description

**systempapername()** returns the name of the default paper to be used by a program. This name is obtained by looking in that order at the **PAPERCONF** environment variable, at the contents of the file returned by **systempapersizefile()** or by using **defaultpapername()** as a last chance.

**defaultpapername()** returns the name of the default paper to use if it is impossible to get its name from the environment.

**systempapersizefile()** returns the path of the papersize file to use. This path is obtained by looking at the **PAPERCONF** environment variable or by calling **defaultpapersizefile()** .

**defaultpapersizefile** returns the path of the default papersize file.

## Environment

**PAPERSIZE**
: Paper size to use regardless of what the papersize file contains.

**PAPERCONF**
: Full path to a file containing the paper size to use.

## Files

**/etc/papersize**
: Contains the name of the system-wide default paper size to be used.

## See Also

***[papersize](https://linux.die.net/man/5/papersize)** (5)*

## Referenced By

**[paperdone](https://linux.die.net/man/3/paperdone)** (3), **[paperinfo](https://linux.die.net/man/3/paperinfo)** (3)