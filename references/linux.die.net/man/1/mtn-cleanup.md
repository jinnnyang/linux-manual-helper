---
title: mtn-cleanup(1) - Linux man page
source: "https://linux.die.net/man/1/mtn-cleanup"
---

# mtn-cleanup(1) - Linux man page

## Name

mtn-cleanup - generate shell variables from monotone workspace options

## Synopsis

**mtn-cleanup**

## Description

**mtn-cleanup** returns a workspace to its pristine state with the minimum of change; missing files are restored, changed files are reverted and new files are removed.

## Bugs

**mtn-cleanup** doesn't look to see if the database happens to be somewhere in the workspace, and might therefore remove it. Future version may take a look at *_MTN/options* to check for this possibility.

## See Also

***[mtn](https://linux.die.net/man/1/mtn)** (1)* ,

## Author

Written by Anthony Edward Cooper <[aecooper@coosoft.plus.com](mailto:aecooper@coosoft.plus.com)>.