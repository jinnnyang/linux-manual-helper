---
title: fix_filename_slashes(3) - Linux man page
source: "https://linux.die.net/man/3/fix_filename_slashes"
---

# fix_filename_slashes(3) - Linux man page

## Name

fix_filename_slashes - Converts all the directory separators to a standard character. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**char *fix_filename_slashes(char *path);**

## Description

Converts all the directory separators in the filename stored in 'path' to a standard character. On DOS and Windows platforms, this is a backslash. On most other platforms this is a slash. Example:

```
char buf[200] = "c:/dos\\backup/weirdo\\test";
...
fix_filename_slashes(buf);
/* Under DOS we would have c:\dos\backup\weirdo\test.
   Under Unix we would have c:/dos/backup/weirdo/test. */
```

## Return Value

Returns a copy of the 'path' parameter.

## See Also

***[fix_filename_case](https://linux.die.net/man/3/fix_filename_case)** (3)* , ***[canonicalize_filename](https://linux.die.net/man/3/canonicalize_filename)** (3)*