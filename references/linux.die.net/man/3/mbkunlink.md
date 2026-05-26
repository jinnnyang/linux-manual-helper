---
title: "mbkunlink(3): delete file in WORK_LIBP - Linux man page"
source: "https://linux.die.net/man/3/mbkunlink"
---

# mbkunlink(3) - Linux man page

## Name

mbkunlink - delete a file in the **WORK_LIBP.**

## Synopsys

```
#include "mut.h"
FILE ∗mbkunlink(name, extension)
char ∗name, ∗extension;
```

## Parameters

*name*

Name of the file to be deleted

*extension*

Extension to the file name

## Description

**mbkunlink** deletes a file, searching it in the path specified with the environment variable **[mbk_work_lib](https://linux.die.net/man/1/mbk_work_lib)** (1). Its main issue is to enable simple file deletion for any program that works with mbk path environment variables.  
The file to be erased is called *name.extension* , if extension is not **NULL** , else it is *name* . If *extension* is the empty string, **""** , then the file name will be *name.* .

## Return Value

**mbkunlink** returns :

- **1**

on failure, ie the file is not in the **MBK_WORK_LIB** path.

**0**

on success.

## Example

```
#include "mut.h"
#include "mph.h"
void update_work_lib(name)
char ∗name;
{
char *path;
```

**if (incatalogdelete(name))**

**if (mbkunlink(name, "cp"))**

**fprintf(stdout, "The file %s.cp was not in the work lib0,**

**name);**

**}**

## See Also

**mbk** (1), **[mbk_work_lib](https://linux.die.net/man/1/mbk_work_lib)** (1), **[unlink](https://linux.die.net/man/3/unlink)** (3).

## Referenced By

**[filepath](https://linux.die.net/man/3/filepath)** (3)