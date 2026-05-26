---
title: humount(1) - Linux man page
source: "https://linux.die.net/man/1/humount"
---

# humount(1) - Linux man page

## Name

humount - remove an HFS volume from the list of known volumes

## Synopsis

humount [ *volume-name-or-path* ]

## Description

**humount** is used to forget about an HFS volume previously mounted with **hmount** . Either the volume's name or the UNIX path to the volume may be used to specify the volume. If no name or path is given, the current volume is assumed.

## Notes

It is not strictly necessary to use this command. It does not affect any physical volumes; it only updates the file named *.hcwd* in the user's home directory used to keep track of the currently known HFS volumes.

## See Also

***[hfsutils](https://linux.die.net/man/1/hfsutils)** (1)* , ***[hmount](https://linux.die.net/man/1/hmount)** (1)*

## Files

$HOME/.hcwd

## Author

Robert Leslie <[rob@mars.org](mailto:rob@mars.org)>

## Referenced By

**[hvol](https://linux.die.net/man/1/hvol)** (1)