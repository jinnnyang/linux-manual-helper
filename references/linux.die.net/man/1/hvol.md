---
title: "hvol(1): display/change current HFS volume - Linux man page"
source: "https://linux.die.net/man/1/hvol"
---

# hvol(1) - Linux man page

## Name

hvol - display or change the current HFS volume

## Synopsis

hvol [ *volume-or-path* ]

## Description

With no arguments, **hvol** displays the name and path to the "current" HFS volume as well as the names and paths of all previously mounted ("known") volumes.

With an argument, **hvol** changes the current volume to be the one specified. Either the name of the volume or the path to its UNIX source can be specified. The volume must have been previously mounted using **hmount** .

A separate "current working directory" is maintained for each mounted volume. This information is kept in a file named *.hcwd* in the user's home directory.

## See Also

***[hfsutils](https://linux.die.net/man/1/hfsutils)** (1)* , ***[hmount](https://linux.die.net/man/1/hmount)** (1)* , ***[humount](https://linux.die.net/man/1/humount)** (1)*

## Files

$HOME/.hcwd

## Author

Robert Leslie <[rob@mars.org](mailto:rob@mars.org)>