---
title: "hcd(1): change working HFS directory - Linux man page"
source: "https://linux.die.net/man/1/hcd"
---

# hcd(1) - Linux man page

## Name

hcd - change working HFS directory

## Synopsis

hcd [ *hfs-path* ]

## Description

**hcd** is used to change the notion of the "current working directory" for the current HFS volume. All subsequent HFS commands will interpret filenames relative to this directory, unless absolute pathnames are used.

If the argument pathname is omitted, **hcd** will change to the root of the current volume.

## See Also

***[hfsutils](https://linux.die.net/man/1/hfsutils)** (1)* , ***[hpwd](https://linux.die.net/man/1/hpwd)** (1)* , ***[hls](https://linux.die.net/man/1/hls)** (1)*

## Files

$HOME/.hcwd

## Bugs

Although absolute pathnames can be given to **hcd** , the full pathname must match the current volume; it cannot specify a path for a different volume. Use **hvol** or **hmount** to change the current volume. (Each volume has its own independent current working directory.)

## Author

Robert Leslie <[rob@mars.org](mailto:rob@mars.org)>

## Referenced By

**[hmkdir](https://linux.die.net/man/1/hmkdir)** (1), **[hmount](https://linux.die.net/man/1/hmount)** (1)