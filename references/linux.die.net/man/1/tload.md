---
title: tload(1) - Linux man page
source: "https://linux.die.net/man/1/tload"
---

# tload(1) - Linux man page

## Name

tload - graphic representation of system load average

## Synopsis

**tload** [ **-V** ] [ **-s** *scale* ] [ **-d** *delay* ] [ *tty* ]

## Description

**tload** prints a graph of the current system load average to the specified *tty* (or the tty of the tload process if none is specified).

### Options

The **-s** *scale* option allows a vertical scale to be specified for the display (in characters between graph ticks); thus, a smaller value represents a larger scale, and vice versa.

The **-d** *delay* sets the delay between graph updates in seconds.

## Files

*/proc/loadavg*

load average information

## See Also

***[ps](https://linux.die.net/man/1/ps)** (1)* , ***[top](https://linux.die.net/man/1/top)** (1)* , ***[uptime](https://linux.die.net/man/1/uptime)** (1)* , ***[w](https://linux.die.net/man/1/w)** (1)*

## Bugs

The **-d** *delay* option sets the time argument for an ***[alarm](https://linux.die.net/man/2/alarm)** (2)* ; if -d 0 is specified, the alarm is set to 0, which will never send the **SIGALRM** and update the display.

## Authors

Branko Lankester, David Engel <[david@ods.com](mailto:david@ods.com)>, and Michael K. Johnson <[johnsonm@redhat.com](mailto:johnsonm@redhat.com)>.

Please send bug reports to <[albert@users.sf.net](mailto:albert@users.sf.net)>