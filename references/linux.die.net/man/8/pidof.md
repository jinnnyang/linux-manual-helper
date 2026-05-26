---
title: "pidof(8): find process ID of running program - Linux man page"
source: "https://linux.die.net/man/8/pidof"
---

# pidof(8) - Linux man page

## Name

pidof -- find the process ID of a running program.

## Synopsis

**pidof** [ **-s** ] [ **-c** ] [ **-x** ] [ **-o** *omitpid* ] [ **-o** *omitpid..* ] **program** [ **program..** ]

## Description

**Pidof** finds the process id's (pids) of the named programs. It prints those id's on the standard output. This program is on some systems used in run-level change scripts, especially when the system has a *System-V* like *rc* structure. In that case these scripts are located in /etc/rc?.d, where ? is the runlevel. If the system has a ***start-stop-daemon** (8)* program that should be used instead.

## Options

-s
: Single shot - this instructs the program to only return one *pid* .

-c
: Only return process ids that are running with the same root directory. This option is ignored for non-root users, as they will be unable to check the current root directory of processes they do not own.

-x
: Scripts too - this causes the program to also return process id's of shells running the named scripts.

-o *omitpid*
: Tells *pidof* to omit processes with that process id. The special pid **%PPID** can be used to name the parent process of the *pidof* program, in other words the calling shell or shell script.

## Exit Status

1. At least one program was found with the requested name.
2. No program was found with the requested name.

## Notes

*pidof* is actually the same program as *killall5* ; the program behaves according to the name under which it is called.

When *pidof* is invoked with a full pathname to the program it should find the pid of, it is reasonably safe. Otherwise it is possible that it returns pids of running programs that happen to have the same name as the program you're after but are actually other programs. Note that that the executable name of running processes is calculated with ***[readlink](https://linux.die.net/man/2/readlink)** (2)* , so symbolic links to executables will also match.

## See Also

***[shutdown](https://linux.die.net/man/8/shutdown)** (8)* , ***[init](https://linux.die.net/man/8/init)** (8)* , ***[halt](https://linux.die.net/man/8/halt)** (8)* , ***[reboot](https://linux.die.net/man/8/reboot)** (8)* , ***[killall5](https://linux.die.net/man/8/killall5)** (8)*

## Author

Miquel van Smoorenburg, [miquels@cistron.nl](mailto:miquels@cistron.nl)

## Referenced By

**[scanmem](https://linux.die.net/man/1/scanmem)** (1)