---
title: "killall5(8): send signal to all processes - Linux man page"
source: "https://linux.die.net/man/8/killall5"
---

# killall5(8) - Linux man page

## Name

killall5 -- send a signal to all processes.

## Synopsis

**killall5** -signalnumber [ **-o** *omitpid* ] [ **-o** *omitpid..* ]

## Description

**killall5** is the SystemV killall command. It sends a signal to all processes except kernel threads and the processes in its own session, so it won't kill the shell that is running the script it was called from. Its primary (only) use is in the **rc** scripts found in the /etc/init.d directory.

## Options

-o *omitpid*
: Tells *killall5* to omit processes with that process id.

## Notes

*killall5* can also be invoked as pidof, which is simply a (symbolic) link to the *killall5* program.

## Exit Status

The program return zero if it killed processes. It return 2 if no process were killed, and 1 if it was unable to find any processes (/proc/ is missing).

## See Also

***[halt](https://linux.die.net/man/8/halt)** (8)* , ***[reboot](https://linux.die.net/man/8/reboot)** (8)* , ***[pidof](https://linux.die.net/man/8/pidof)** (8)*

## Author

Miquel van Smoorenburg, [miquels@cistron.nl](mailto:miquels@cistron.nl)