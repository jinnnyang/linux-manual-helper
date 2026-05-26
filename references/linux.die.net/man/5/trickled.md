---
title: trickled.conf(5) - Linux man page
source: "https://linux.die.net/man/5/trickled.conf"
---

# trickled.conf(5) - Linux man page

## Name

**trickled.conf** - format of the configuration file used by **[trickled](https://linux.die.net/man/8/trickled)** (8).

## Description

The configuration file format is quite simple. Sections are delimited by square brackets:

[Section]

And options within brackets sections are simple key value pairs:

Option = Value

## Options

Per-application customizable variables are specified within sections with section names matching the application name. The options are:

```
Priority
```

: 
  Sets the priority of the application, see **[trickled](https://linux.die.net/man/8/trickled)** (8) for details.
  
  **Time-Smoothing**  
  Sets the time smoothing parameter of the application, see **[trickled](https://linux.die.net/man/8/trickled)** (8) for an details.
  
  **Length-Smoothing**  
  Sets the length smoothing parameter of the application, see **[trickled](https://linux.die.net/man/8/trickled)** (8) for details.
  
  ## Examples

```
[ssh]
Priority = 1
Time-Smoothing = 0.1
Length-Smoothing = 2
[ftp]
Priority = 8
Time-Smoothing = 5
Length-Smoothing = 20
```

## See Also

**[trickle](https://linux.die.net/man/1/trickle)** (1), **[syslog](https://linux.die.net/man/3/syslog)** (3), **netintro** (4)

## Authors

**trickled.conf** has been developed by Marius Aamodt Eriksen <[marius@monkey.org](mailto:marius@monkey.org)>.

BSD March 3, 2003 BSD