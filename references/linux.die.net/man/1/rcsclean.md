---
title: "rcsclean(1): clean up working files - Linux man page"
source: "https://linux.die.net/man/1/rcsclean"
---

# rcsclean(1) - Linux man page

## Name

rcsclean - clean up working files

## Synopsis

**rcsclean** [ *options* ] [ *file* ... ]

## Description

**rcsclean** removes files that are not being worked on. **rcsclean -u** also unlocks and removes files that are being worked on but have not changed.

For each *file* given, **rcsclean** compares the working file and a revision in the corresponding file. If it finds a difference, it does nothing. Otherwise, it first unlocks the revision if the **-u** option is given, and then removes the working file unless the working file is writable and the revision is locked. It logs its actions by outputting the corresponding **rcs -u** and **rm -f** commands on the standard output.

Files are paired as explained in ***[ci](https://linux.die.net/man/1/ci)** (1)* . If no *file* is given, all working files in the current directory are cleaned. Pathnames matching an suffix denote files; all others denote working files.

The number of the revision to which the working file is compared may be attached to any of the options **-n** , **-q** , **-r** , or **-u** . If no revision number is specified, then if the **-u** option is given and the caller has one revision locked, **rcsclean** uses that revision; otherwise **rcsclean** uses the latest revision on the default branch, normally the root.

**rcsclean** is useful for **clean** targets in makefiles. See also ***[rcsdiff](https://linux.die.net/man/1/rcsdiff)** (1)* , which prints out the differences, and ***[ci](https://linux.die.net/man/1/ci)** (1)* , which normally reverts to the previous revision if a file was not changed.

## Options

**-k** *subst*
: Use *subst* style keyword substitution when retrieving the revision for comparison. See ***[co](https://linux.die.net/man/1/co)** (1)* for details.

**-n** [ *rev* ]
: Do not actually remove any files or unlock any revisions. Using this option will tell you what **rcsclean** would do without actually doing it.

**-q** [ *rev* ]
: Do not log the actions taken on standard output.

**-r** [ *rev* ]
: This option has no effect other than specifying the revision for comparison.

**-T**
: Preserve the modification time on the file even if the file changes because a lock is removed. This option can suppress extensive recompilation caused by a ***[make](https://linux.die.net/man/1/make)** (1)* dependency of some other copy of the working file on the file. Use this option with care; it can suppress recompilation even when it is needed, i.e. when the lock removal would mean a change to keyword strings in the other working file.

**-u** [ *rev* ]
: Unlock the revision if it is locked and no difference is found.

**-V**
: Print 's version number.

**-V** *n*
: Emulate version *n* . See ***[co](https://linux.die.net/man/1/co)** (1)* for details.

**-x** *suffixes*
: Use *suffixes* to characterize files. See ***[ci](https://linux.die.net/man/1/ci)** (1)* for details.

**-z** *zone*
: Use *zone* as the time zone for keyword substitution; see ***[co](https://linux.die.net/man/1/co)** (1)* for details.

## Examples

> rcsclean *.c *.h

removes all working files ending in **.c** or **.h** that were not changed since their checkout.

> rcsclean

removes all working files in the current directory that were not changed since their checkout.

## Files

**rcsclean** accesses files much as ***[ci](https://linux.die.net/man/1/ci)** (1)* does.

## Environment

**RCSINIT**
: options prepended to the argument list, separated by spaces. A backslash escapes spaces within an option. The **RCSINIT** options are prepended to the argument lists of most commands. Useful **RCSINIT** options include **-q** , **-V** , **-x** , and **-z** .

## Diagnostics

The exit status is zero if and only if all operations were successful. Missing working files and files are silently ignored.

## Identification

Author: Walter F. Tichy.  
Manual Page Revision: ; Release Date: .  
Copyright © 1982, 1988, 1989 Walter F. Tichy.  
Copyright © 1990, 1991, 1992, 1993 Paul Eggert.

## See Also

***[ci](https://linux.die.net/man/1/ci)** (1)* , ***[co](https://linux.die.net/man/1/co)** (1)* , ***[ident](https://linux.die.net/man/1/ident)** (1)* , ***[rcs](https://linux.die.net/man/1/rcs)** (1)* , ***[rcsdiff](https://linux.die.net/man/1/rcsdiff)** (1)* , ***[rcsintro](https://linux.die.net/man/1/rcsintro)** (1)* , ***[rcsmerge](https://linux.die.net/man/1/rcsmerge)** (1)* , ***[rlog](https://linux.die.net/man/1/rlog)** (1)* , ***[rcsfile](https://linux.die.net/man/5/rcsfile)** (5)*  
Walter F. Tichy, A System for Version Control, *SoftwarePractice & Experience* **15** , 7 (July 1985), 637-654.

## Bugs

At least one *file* must be given in older Unix versions that do not provide the needed directory scanning operations.

## Referenced By

**[rcsfreeze](https://linux.die.net/man/1/rcsfreeze)** (1)