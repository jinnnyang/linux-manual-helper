---
title: "mbk_cata_lib(1): define mbk catalog directory - Linux man page"
source: "https://linux.die.net/man/1/mbk_cata_lib"
---

# mbk_cata_lib(1) - Linux man page

## Name

MBK_CATA_LIB - define the mbk catalog directory

## Synopsys

```
c-shell running
setenv MBK_CATA_LIB path1:path2:path3:...:...:pathn
```

## Description

**MBK_CATA_LIB** sets the directories that are to be searched thru for reading. When instanciating a cell for example, the first cell that is found with the given name is loaded in memory.  
The seaching mecanism first look in **[mbk_work_lib](https://linux.die.net/man/1/mbk_work_lib)** (1), and then, in path1 thru pathn, in the order defined by the user when typing the setenv command. This directories are considered to be, from a mbk point of view, read only.  
The pathi arguments must be actually accessible pathes on your host machine.

## Errors

**"mbk_fopen : can't open file 'unix_path/file.xx' thru directories : path1, ..., pathn"**

: This occurs when either the unix path is irrelevent, or when the file doesn't exist. This can also be a unix right problem if the file is not accessible for reading, but this is seldom.

## Example

**setenv MBK_CATA_LIB ~fred/crechan/uom:/labo/sclib**

## Diagnostics

Only the first path may be given with a '~', since the shell extents it only when seen first.

## See Also

**[mbk](https://linux.die.net/man/3/mbk)** (3), **[genlib](https://linux.die.net/man/1/genlib)** (1), **[mbk_work_lib](https://linux.die.net/man/1/mbk_work_lib)** (1).

## Referenced By

**[catal](https://linux.die.net/man/5/catal)** (5), **[cougar](https://linux.die.net/man/1/cougar)** (1), **[filepath](https://linux.die.net/man/3/filepath)** (3), **[genlib_loins](https://linux.die.net/man/3/genlib_loins)** (3), **[genlib_loinse](https://linux.die.net/man/3/genlib_loinse)** (3), **[genlib_place](https://linux.die.net/man/3/genlib_place)** (3), **[genlib_place_bottom](https://linux.die.net/man/3/genlib_place_bottom)** (3), **[genlib_place_left](https://linux.die.net/man/3/genlib_place_left)** (3), **[genlib_place_on](https://linux.die.net/man/3/genlib_place_on)** (3), **[genlib_place_right](https://linux.die.net/man/3/genlib_place_right)** (3), **[genlib_place_top](https://linux.die.net/man/3/genlib_place_top)** (3), **[graal](https://linux.die.net/man/1/graal)** (1), **[incatalog](https://linux.die.net/man/3/incatalog)** (3), **[incatalogdelete](https://linux.die.net/man/3/incatalogdelete)** (3), **[incatalogfeed](https://linux.die.net/man/3/incatalogfeed)** (3), **[incataloggds](https://linux.die.net/man/3/incataloggds)** (3), **[loadlofig](https://linux.die.net/man/3/loadlofig)** (3), **[loadphfig](https://linux.die.net/man/3/loadphfig)** (3), **[lvx](https://linux.die.net/man/1/lvx)** (1), **[mbk_catal_name](https://linux.die.net/man/1/mbk_catal_name)** (1), **[mbkfopen](https://linux.die.net/man/3/mbkfopen)** (3), **[ring](https://linux.die.net/man/1/ring)** (1), **[s2r](https://linux.die.net/man/1/s2r)** (1), **[vasy](https://linux.die.net/man/1/vasy)** (1), **[xsch](https://linux.die.net/man/1/xsch)** (1)