---
title: "fatback(1): manual page for fatback - Linux man page"
source: "https://linux.die.net/man/1/fatback"
---

# fatback(1) - Linux man page

## Name

fatback - manual page for fatback v0.1.1

## Synopsis

**fatback** [ *FILE* ] [ *OPTION* ]...

## Description

Undelete files from FAT filesystems. fatback v0.1.1 (c) 2000-2001 DoD Computer Forensics Lab By SrA Nicholas Harbour

**-o** , **--output** = *DIR*
: specifies a directory to place output files

**-a** , **--auto**
: auto undelete mode. non-interactively recovers all deleted files

**-l** , **--log** = *LOGFILE*
: specifies a file to audit log to.

**--level** = *LOGLEVEL*
: control how much audit logging information to display. 1 is lowest 10 is highest

**-p** , **--partition** = *PNUM*
: go directly to PNUM partition

**-s** , **--single**
: force into single partition mode

**-z** , **--sectsize** = *SIZE*
: adjust the sector size. default is 512

**-m** , **--mmap**
: use mmap() file I/O for improved performance

**-h** , **--help**
: display this help screen

## Reporting Bugs

Report bugs to <[harbourn@dcfl.gov](mailto:harbourn@dcfl.gov)>

(c) 2000-2001 DoD Computer Forensics Lab By SrA Nicholas Harbour

## See Also

The full documentation for **fatback** is maintained as a Texinfo manual. If the **info** and **fatback** programs are properly installed at your site, the command

**info fatback**

should give you access to the complete manual.