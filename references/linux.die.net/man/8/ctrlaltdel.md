---
title: ctrlaltdel(8) - Linux man page
source: "https://linux.die.net/man/8/ctrlaltdel"
---

# ctrlaltdel(8) - Linux man page

## Name

ctrlaltdel - set the function of the Ctrl-Alt-Del combination

## Synopsis

**ctrlaltdel hard** | **soft**

## Description

Based on examination of the *linux/kernel/sys.c* code, it is clear that there are two supported functions that the Ctrl-Alt-Del sequence can perform: a *hard* reset, which immediately reboots the computer without calling ***[sync](https://linux.die.net/man/2/sync)** (2)* and without any other preparation; and a *soft* reset, which sends the SIGINT (interrupt) signal to the **init** process (this is always the process with PID 1). If this option is used, the ***[init](https://linux.die.net/man/8/init)** (8)* program must support this feature. Since there are now several ***[init](https://linux.die.net/man/8/init)** (8)* programs in the Linux community, please consult the documentation for the version that you are currently using.

**ctrlaltdel** is usually used in the */etc/rc.local* file.

## Files

*/etc/rc.local*

## See Also

***[init](https://linux.die.net/man/8/init)** (8)*

## Author

Peter Orbaek ([poe@daimi.aau.dk](mailto:poe@daimi.aau.dk))

## Availability

The ctrlaltdel command is part of the util-linux-ng package and is available from [ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/](ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/).

## Referenced By

**[reboot](https://linux.die.net/man/2/reboot)** (2)