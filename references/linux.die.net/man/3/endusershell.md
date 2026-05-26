---
title: "endusershell(3): permitted user shells - Linux man page"
source: "https://linux.die.net/man/3/endusershell"
---

# endusershell(3) - Linux man page

## Name

getusershell, setusershell, endusershell - get permitted user shells

## Synopsis

```
#include <unistd.h>

char *getusershell(void);

void setusershell(void);

void endusershell(void);
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**getusershell** (), **setusershell** (), **endusershell** ():
: _BSD_SOURCE || (_XOPEN_SOURCE && _XOPEN_SOURCE < 500)

## Description

The **getusershell** () function returns the next line from the file */etc/shells* , opening the file if necessary. The line should contain the pathname of a valid user shell. If */etc/shells* does not exist or is unreadable, **getusershell** () behaves as if */bin/sh* and */bin/csh* were listed in the file.

The **setusershell** () function rewinds */etc/shells* .

The **endusershell** () function closes */etc/shells* .

## Return Value

The **getusershell** () function returns a NULL pointer on end-of-file.

## Files

```
/etc/shells
```

## Conforming To

4.3BSD.

## See Also

**[shells](https://linux.die.net/man/5/shells)** (5)