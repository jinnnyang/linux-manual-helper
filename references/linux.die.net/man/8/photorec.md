---
title: photorec(8) - Linux man page
source: "https://linux.die.net/man/8/photorec"
---

# photorec(8) - Linux man page

## Name

photorec - Recover lost files from harddisk, digital camera and cdrom

## Synopsis

**photorec [/log] [/debug] [/d recup_dir] [device|image.dd|image.e01]**

**photorec /version**

## Description

**PhotoRec** is file data recovery software designed to recover lost files including video, documents and archives from Hard Disks and CDRom and lost pictures (Photo Recovery) from digital camera memory. PhotoRec ignores the filesystem and goes after the underlying data, so it'll work even if your media's filesystem is severely damaged or formatted. PhotoRec is safe to use, it will never attempt to write to the drive or memory support you are about to recover lost data from.

## Options

**/log**
: create a photorec.log file

**/debug**
: add debug information

## See Also

*****[testdisk](https://linux.die.net/man/8/testdisk)** (8)*** **,** ***[fdisk](https://linux.die.net/man/8/fdisk)** (8)* .

## Author

PhotoRec 6.12, Data Recovery Utility, May 2011  
Christophe GRENIER <[grenier@cgsecurity.org](mailto:grenier@cgsecurity.org)>  
[http://www.cgsecurity.org](http://www.cgsecurity.org/)

## Referenced By

**[fidentify](https://linux.die.net/man/8/fidentify)** (8)