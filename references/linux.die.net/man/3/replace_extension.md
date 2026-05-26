---
title: replace_extension(3) - Linux man page
source: "https://linux.die.net/man/3/replace_extension"
---

# replace_extension(3) - Linux man page

## Name

replace_extension - Replaces filename+extension with a new extension tail. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**char *replace_extension(char *dest, const char *filename, const char *ext, int size);**

## Description

Replaces the specified filename+extension with a new extension tail, storing at most 'size' bytes into the 'dest' buffer. If the filename doesn't have any extension at all, 'ext' will be appended to it, adding a dot character if needed. You can use the same buffer both as input and output because Allegro internally works on a copy of the input before touching 'dest'. Example:

```
replace_extension(buf, "C:\\game\\prog.exe",
                  "dat", sizeof(buf));
```

## Return Value

Returns a copy of the 'dest' parameter.

## See Also

***[get_extension](https://linux.die.net/man/3/get_extension)** (3)* , ***[replace_filename](https://linux.die.net/man/3/replace_filename)** (3)*