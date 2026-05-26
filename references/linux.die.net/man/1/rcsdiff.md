---
title: "rcsdiff(1): compare RCS revisions - Linux man page"
source: "https://linux.die.net/man/1/rcsdiff"
---

# rcsdiff(1) - Linux man page

## Name

rcsdiff - compare RCS revisions

## Synopsis

**rcsdiff** [ **-k** *subst* ] [ **-q** ] [ **-r** *rev1* [ **-r** *rev2* ] ] [ **-T** ] [ **-V** [ *n* ] ] [ **-x** *suffixes* ] [ **-z** *zone* ] [ *diff options* ] *file ...*

## Description

**rcsdiff** runs ***[diff](https://linux.die.net/man/1/diff)** (1)* to compare two revisions of each file given.

Pathnames matching an suffix denote files; all others denote working files. Names are paired as explained in ***[ci](https://linux.die.net/man/1/ci)** (1)* .

The option **-q** suppresses diagnostic output. Zero, one, or two revisions may be specified with **-r** . The option **-k** *subst* affects keyword substitution when extracting revisions, as described in ***[co](https://linux.die.net/man/1/co)** (1)* ; for example, **-kk -r1.1 -r1.2** ignores differences in keyword values when comparing revisions **1.1** and **1.2** . To avoid excess output from locker name substitution, **-kkvl** is assumed *if (1)* at most one revision option is given, (2) no **-k** option is given, (3) **-kkv** is the default keyword substitution, *and (4)* the working file's mode would be produced by **co -l** . See ***[co](https://linux.die.net/man/1/co)** (1)* for details about **-T** , **-V** , **-x** and **-z** . Otherwise, all options of ***[diff](https://linux.die.net/man/1/diff)** (1)* that apply to regular files are accepted, with the same meaning as for **diff** .

If both *rev1* and *rev2* are omitted, **rcsdiff** compares the latest revision on the default branch (by default the trunk) with the contents of the corresponding working file. This is useful for determining what you changed since the last checkin.

If *rev1* is given, but *rev2* is omitted, **rcsdiff** compares revision *rev1* of the file with the contents of the corresponding working file.

If both *rev1* and *rev2* are given, **rcsdiff** compares revisions *rev1* and *rev2* of the file.

Both *rev1* and *rev2* may be given numerically or symbolically.

## Example

The command

**rcsdiff f.c**

compares the latest revision on the default branch of the file to the contents of the working file **f.c** .

## Environment

**RCSINIT**
: options prepended to the argument list, separated by spaces. See ***[ci](https://linux.die.net/man/1/ci)** (1)* for details.

## Diagnostics

Exit status is 0 for no differences during any comparison, 1 for some differences, 2 for trouble.

## Identification

Author: Walter F. Tichy.  
Manual Page Revision: ; Release Date: .  
Copyright © 1982, 1988, 1989 Walter F. Tichy.  
Copyright © 1990, 1991, 1992, 1993 Paul Eggert.

## See Also

***[ci](https://linux.die.net/man/1/ci)** (1)* , ***[co](https://linux.die.net/man/1/co)** (1)* , ***[diff](https://linux.die.net/man/1/diff)** (1)* , ***[ident](https://linux.die.net/man/1/ident)** (1)* , ***[rcs](https://linux.die.net/man/1/rcs)** (1)* , ***[rcsintro](https://linux.die.net/man/1/rcsintro)** (1)* , ***[rcsmerge](https://linux.die.net/man/1/rcsmerge)** (1)* , ***[rlog](https://linux.die.net/man/1/rlog)** (1)*  
Walter F. Tichy, A System for Version Control, *SoftwarePractice & Experience* **15** , 7 (July 1985), 637-654.

## Referenced By

**[rcsclean](https://linux.die.net/man/1/rcsclean)** (1), **[rcsfile](https://linux.die.net/man/5/rcsfile)** (5)