---
title: "mbk_work_lib(1): define mbk working directory - Linux man page"
source: "https://linux.die.net/man/1/mbk_work_lib"
---

# mbk_work_lib(1) - Linux man page

## Name

MBK_WORK_LIB - define the mbk working directory

## Synopsys

```
c-shell running
setenv MBK_WORK_LIB unix path
```

## Description

**MBK_WORK_LIB** sets the directory where are saved the results of an invocation of mbk or genlib. This directory is considered to be, from an mbk point of view, read and write.  
Also, when a file is searched for reading, the first directory to be looked at is the **MBK_WORK_LIB** , and then the one defined in **[mbk_cata_lib](https://linux.die.net/man/1/mbk_cata_lib)** (1).  
The unix path argument must be a actually accessible path on your host machine.

## Errors

**"mbk_fopen : can't open file 'unix_path/file.xx'"**

: This occurs when either the unix path is irrelevent, or when the file doesn't exist if it is open for reading, or when you don't have the right on the file or directory while trying to write it.

## Example

**setenv MBK_WORK_LIB ~fred/crechan/uom**

## See Also

**[mbk](https://linux.die.net/man/3/mbk)** (3), **[genlib](https://linux.die.net/man/1/genlib)** (1), **[mbk_cata_lib](https://linux.die.net/man/1/mbk_cata_lib)** (1).

## Referenced By

**[boom](https://linux.die.net/man/1/boom)** (1), **[catal](https://linux.die.net/man/5/catal)** (5), **[cougar](https://linux.die.net/man/1/cougar)** (1), **[filepath](https://linux.die.net/man/3/filepath)** (3), **[genlib_loins](https://linux.die.net/man/3/genlib_loins)** (3), **[genlib_loinse](https://linux.die.net/man/3/genlib_loinse)** (3), **[genlib_place](https://linux.die.net/man/3/genlib_place)** (3), **[genlib_place_bottom](https://linux.die.net/man/3/genlib_place_bottom)** (3), **[genlib_place_left](https://linux.die.net/man/3/genlib_place_left)** (3), **[genlib_place_on](https://linux.die.net/man/3/genlib_place_on)** (3), **[genlib_place_right](https://linux.die.net/man/3/genlib_place_right)** (3), **[genlib_place_top](https://linux.die.net/man/3/genlib_place_top)** (3), **[genlib_save_lofig](https://linux.die.net/man/3/genlib_save_lofig)** (3), **[genlib_save_phfig](https://linux.die.net/man/3/genlib_save_phfig)** (3), **[genlib_save_phsc](https://linux.die.net/man/3/genlib_save_phsc)** (3), **[incatalog](https://linux.die.net/man/3/incatalog)** (3), **[incatalogdelete](https://linux.die.net/man/3/incatalogdelete)** (3), **[incatalogfeed](https://linux.die.net/man/3/incatalogfeed)** (3), **[incataloggds](https://linux.die.net/man/3/incataloggds)** (3), **[loadlofig](https://linux.die.net/man/3/loadlofig)** (3), **[loadphfig](https://linux.die.net/man/3/loadphfig)** (3), **[lvx](https://linux.die.net/man/1/lvx)** (1), **[mbk_catal_name](https://linux.die.net/man/1/mbk_catal_name)** (1), **[mbkfopen](https://linux.die.net/man/3/mbkfopen)** (3), **[mbkunlink](https://linux.die.net/man/3/mbkunlink)** (3), **[ring](https://linux.die.net/man/1/ring)** (1), **[s2r](https://linux.die.net/man/1/s2r)** (1), **[savelofig](https://linux.die.net/man/3/savelofig)** (3), **[savephfig](https://linux.die.net/man/3/savephfig)** (3), **[scapin](https://linux.die.net/man/1/scapin)** (1), **[syf](https://linux.die.net/man/1/syf)** (1), **[vasy](https://linux.die.net/man/1/vasy)** (1), **[xpat](https://linux.die.net/man/1/xpat)** (1), **[xsch](https://linux.die.net/man/1/xsch)** (1)