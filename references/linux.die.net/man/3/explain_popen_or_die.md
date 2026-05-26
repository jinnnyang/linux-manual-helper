---
title: explain_popen_or_die(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/explain_popen_or_die"
---

# explain_popen_or_die(3) - Linux man page

## Name

explain_popen_or_die - process I/O and report errors

## Synopsis

#include <libexplain/popen.h>  
FILE *explain_popen_or_die(const char *command, const char *flags);

## Description

The **explain_popen_or_die** function is used to call the **[popen](https://linux.die.net/man/3/popen)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from **[explain_popen](https://linux.die.net/man/3/explain_popen)** (3), and then the process terminates by calling exit(EXIT_FAILURE).

This function is intended to be used in a fashion similar to the following example:

: 
  ```
  FILE *fp = explain_popen_or_die(command, flags);
  ```

*command*

The command, exactly as to be passed to the **[popen](https://linux.die.net/man/3/popen)** (3) system call.

*flags*

The flags, exactly as to be passed to the **[popen](https://linux.die.net/man/3/popen)** (3) system call.
Returns:
: This function only returns on success, see **[popen](https://linux.die.net/man/3/popen)** (3) for more information. On failure, prints an explanation and exits.

## See Also

**[popen](https://linux.die.net/man/3/popen)** (3)

: process I/O

**[explain_popen](https://linux.die.net/man/3/explain_popen)** (3)
: explain **[popen](https://linux.die.net/man/3/popen)** (3) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEPdi32DSsYWsChHEeqW6_3o&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRZjgf7jD0ZAWPJJci_mfltieIhMV_eWhWc2n1miYd7pPjJbIUFGLSCwAEggFsCM-tQy4v4bTQeL1ctn3DWi3yZTytoSw)