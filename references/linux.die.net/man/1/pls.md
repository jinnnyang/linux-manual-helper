---
title: "pls(1): directory contents - Linux man page"
source: "https://linux.die.net/man/1/pls"
---

# pls(1) - Linux man page

## Name

pls - list directory contents

## Synopsis

**pls** [-a] [-h] [ *DIRECTORY* ]

## Description

**pls** list the contents of a directory on a device connected through SynCE.

Forward slashes ('/') on the command line are converted to backward slashes ('\').

File attributes
A Archive
C Compressed
D Directory
H Hidden
I In ROM
M ROM module (can only be executed, not read!)
N Normal
R Read-only
S System
T Temporary

## Options

-a
: Show all files including those marked as hidden.

-h
: Display help message.

*DIRECTORY*
: The full path name to the directory. If this parameter is omitted, the contents of the "My Documents folder" is listed.

## Author

This manual page was written by David Eriksson <[twogood@users.sourceforge.net](mailto:twogood@users.sourceforge.net)>.

## See Also

***[synce](https://linux.die.net/man/1/synce)** (1) **[pcp](https://linux.die.net/man/1/pcp)** (1) **pls** (1) **[prm](https://linux.die.net/man/1/prm)** (1) **[pmkdir](https://linux.die.net/man/1/pmkdir)** (1) **[prmdir](https://linux.die.net/man/1/prmdir)** (1)*

## Referenced By

**[pmv](https://linux.die.net/man/1/pmv)** (1)