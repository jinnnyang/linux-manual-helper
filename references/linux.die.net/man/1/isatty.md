---
title: isatty(1) - Linux man page
source: "https://linux.die.net/man/1/isatty"
---

# isatty(1) - Linux man page

## Name

isatty - test if the specified file descriptor is a tty

**Synopsis**

isatty [FILE DESCRIPTOR]

where FILE DESCRIPTOR may be either the number of a file descriptor, or one of the strings stdin, stdout and stderr.

If the specified file descriptor is a tty, the exit status of the command is zero, otherwise, it is non-zero.