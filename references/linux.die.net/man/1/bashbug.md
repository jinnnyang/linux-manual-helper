---
title: "bashbug(1): report bug in bash - Linux man page"
source: "https://linux.die.net/man/1/bashbug"
---

# bashbug(1) - Linux man page

## Name

bashbug - report a bug in bash

## Synopsis

**bashbug** [ *--version* ] [ *--help* ] [ *email-address* ]

## Description

**bashbug** is a shell script to help the user compose and mail bug reports concerning bash in a standard format. **bashbug** invokes the editor specified by the environment variable **EDITOR** on a temporary copy of the bug report format outline. The user must fill in the appropriate fields and exit the editor. **bashbug** then mails the completed report to *[bug-bash@gnu.org](mailto:bug-bash@gnu.org)* , or *email-address* . If the report cannot be mailed, it is saved in the file *dead.bashbug* in the invoking user's home directory.

The bug report format outline consists of several sections. The first section provides information about the machine, operating system, the bash version, and the compilation environment. The second section should be filled in with a description of the bug. The third section should be a description of how to reproduce the bug. The optional fourth section is for a proposed fix. Fixes are encouraged.

## Environment

**bashbug** will utilize the following environment variables if they exist:

**EDITOR**
: Specifies the preferred editor. If **EDITOR** is not set, **bashbug** defaults to **emacs** .

**HOME**
: Directory in which the failed bug report is saved if the mail fails.

**TMPDIR**
: Directory in which to create temporary files and directories.

## See Also

***[bash](https://linux.die.net/man/1/bash)** (1)*

## Authors

Brian Fox, Free Software Foundation  
[bfox@gnu.org](mailto:bfox@gnu.org)

Chet Ramey, Case Western Reserve University  
[chet@po.cwru.edu](mailto:chet@po.cwru.edu)

## Referenced By

**[octave-bug](https://linux.die.net/man/1/octave-bug)** (1)