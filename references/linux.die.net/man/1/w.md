---
title: "w(1): who is logged on/what they are doing - Linux man page"
source: "https://linux.die.net/man/1/w"
---

# w(1) - Linux man page

## Name

w - Show who is logged on and what they are doing.

## Synopsis

**w -** [ **husfV** ] [ *user* ]

## Description

**w** displays information about the users currently on the machine, and their processes. The header shows, in this order, the current time, how long the system has been running, how many users are currently logged on, and the system load averages for the past 1, 5, and 15 minutes.

The following entries are displayed for each user: login name, the tty name, the remote host, login time, idle time, JCPU, PCPU, and the command line of their current process.

The JCPU time is the time used by all processes attached to the tty. It does not include past background jobs, but does include currently running background jobs.

The PCPU time is the time used by the current process, named in the "what" field.

## Command-line Options

**-h**
: Don't print the header.

**-u**
: Ignores the username while figuring out the current process and cpu times. To demonstrate this, do a "su" and do a "w" and a "w -u".

**-s**
: Use the short format. Don't print the login time, JCPU or PCPU times.

**-f**
: Toggle printing the **from** (remote hostname) field. The default as released is for the **from** field to not be printed, although your system administrator or distribution maintainer may have compiled a version in which the **from** field is shown by default.

**-V**
: Display version information.

**user**
: Show information about the specified user only.

## Files

*/var/run/utmp*
: information about who is currently logged on

*/proc*
: process information

## See Also

***[free](https://linux.die.net/man/1/free)** (1)* , ***[ps](https://linux.die.net/man/1/ps)** (1)* , ***[top](https://linux.die.net/man/1/top)** (1)* , ***[uptime](https://linux.die.net/man/1/uptime)** (1)* , ***[utmp](https://linux.die.net/man/5/utmp)** (5)* , ***[who](https://linux.die.net/man/1/who)** (1)*

## Authors

**w** was re-written almost entirely by Charles Blake, based on the version by Larry Greenfield <[greenfie@gauss.rutgers.edu](mailto:greenfie@gauss.rutgers.edu)> and Michael K. Johnson <[johnsonm@redhat.com](mailto:johnsonm@redhat.com)>.

Please send bug reports to <[albert@users.sf.net](mailto:albert@users.sf.net)>

## Referenced By

**[finger](https://linux.die.net/man/1/finger)** (1), **[ncl_tditri](https://linux.die.net/man/3/ncl_tditri)** (3), **[procinfo](https://linux.die.net/man/8/procinfo)** (8), **[rpc.rusersd](https://linux.die.net/man/8/rpc.rusersd)** (8), **[rwhod](https://linux.die.net/man/8/rwhod)** (8), **[shellinaboxd](https://linux.die.net/man/1/shellinaboxd)** (1), **[tload](https://linux.die.net/man/1/tload)** (1), **[whowatch](https://linux.die.net/man/1/whowatch)** (1)