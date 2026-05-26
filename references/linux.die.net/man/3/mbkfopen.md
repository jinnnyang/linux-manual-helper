---
title: mbkfopen(3) - Linux man page
source: "https://linux.die.net/man/3/mbkfopen"
---

# mbkfopen(3) - Linux man page

## Name

mbkfopen - open a file with several search pathes

## Synopsys

```
#include "mut.h"
FILE ∗mbkfopen(name, extension, mode)
char ∗name, ∗extension, ∗mode;
```

## Parameters

*name*

Name of the file to be opened

*extension*

Extension to the file name

*model*

File opening mode

## Description

**mbkfopen** opens a file, searching it through the pathes given in the environment variables **[mbk_cata_lib](https://linux.die.net/man/1/mbk_cata_lib)** (1) and **[mbk_work_lib](https://linux.die.net/man/1/mbk_work_lib)** (1). Its main issue is to enable simple file access for any program that works with mbk path environment variables.  
The file to be opened is called *name.extension* , if extension is not **NULL** , else it is *name* . If *extension* is the empty string, **""** , then the file name will be *name.* .  
The legal values for *mode* are

**READ_TEXT**

opens for reading

**WRITE_TEXT**

discards and opens for writting

since disk access should be a straight forward operation knowing mbk's needs.

The search algorithm depends on the value of *mode* . If *mode* is **WRITE_TEXT** , then the file is open for writting in **[mbk_work_lib](https://linux.die.net/man/1/mbk_work_lib)** (1). If *mode* is **READ_TEXT** then the file is first searched through **[mbk_work_lib](https://linux.die.net/man/1/mbk_work_lib)** (1), and if not found, through each directory specified in **[mbk_cata_lib](https://linux.die.net/man/1/mbk_cata_lib)** (1), in the order of declaration under unix. No internal hash table is generated, in order to let the user choose its directory priority. As soon as the file is found, it is opened. There is no check for redundant files in the specified pathes, since it is neither illegal nor bad to have many files with the same names.

## Return Value

**mbkfopen** returns a pointer to the opened file. If the file read or write access are violated, or the file not found, a **NULL** pointer is returned.

## Error

**"∗∗∗ mbk error ∗∗∗ mbkfopen : unknown file opening mode** *mode* **"**

: The *mode* parameter is not one of the two legal values.

## Example

```
#include "mut.h"
#include "mph.h"
phfig_list ∗load_vti_ph(name)
char ∗name;
{
FILE ∗file;
```

**if ((file = mbkfopen(name, "cp", READ_TEXT)) == NULL) {**

**(void)fprintf(stderr, "Pfhhh, can't open** *name.cp* **\n");**

**EXIT();**

**}**

**ph_parse(file);**

**}**

## See Also

**mbk** (1), **[mbk_cata_lib](https://linux.die.net/man/1/mbk_cata_lib)** (1), **[mbk_work_lib](https://linux.die.net/man/1/mbk_work_lib)** (1), **[loadlofig](https://linux.die.net/man/3/loadlofig)** (3), **[loadphfig](https://linux.die.net/man/3/loadphfig)** (3), **[savelofig](https://linux.die.net/man/3/savelofig)** (3), **[savephfig](https://linux.die.net/man/3/savephfig)** (3), **[fopen](https://linux.die.net/man/3/fopen)** (3).

## Referenced By

**[filepath](https://linux.die.net/man/3/filepath)** (3)