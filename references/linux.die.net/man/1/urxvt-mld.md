---
title: "urxvt-mld(1): urxvt-ml terminal daemon - Linux man page"
source: "https://linux.die.net/man/1/urxvt-mld"
---

# urxvt-mld(1) - Linux man page

## Name

urxvt-mld - urxvt-ml terminal daemon

## Synopsis

**urxvt-mld** [-q|--quiet] [-o|--opendisplay] [-f|--fork] [-m|--mlock]

**urxvt-mld** -q -o -f # for .xsession use

## Description

This manpage describes the urxvt-mld daemon, which is the same vt102 terminal emulator as urxvt-ml, but runs as a daemon that can open multiple terminal windows within the same process.

You can run it from your X startup scripts, for example, although it is not dependent on a working DISPLAY and, in fact, can open windows on multiple X displays on the same time.

Advantages of running a urxvt-ml daemon include faster creation time for terminal windows and a lot of saved memory.

The disadvantage is a possible impact on stability - if the main program crashes, all processes in the terminal windows are terminated. For example, as there is no way to cleanly react to abnormal connection closes, "xkill" and server resets/restarts will kill the **urxvt-mld** instance including all windows it has opened.

## Options

**urxvt-mld** currently understands a few options only. Bundling of options is not yet supported.

**-q** , **--quiet**
: Normally, **urxvt-mld** outputs the message "rxvt-unicode daemon listening on <path>" after binding to its control socket. This option will suppress this message (errors and warnings will still be logged).

**-o** , **--opendisplay**
: 
  This forces **urxvt-mld** to open a connection to the current $DISPLAY and keep it open.
  
  This is useful if you want to bind an instance of **urxvt-mld** to the lifetime of a specific display/server. If the server does a reset, **urxvt-mld** will be killed automatically.

**-f** , **--fork**
: This makes **urxvt-mld** fork after it has bound itself to its control socket.

**-m** , **--mlock**
: 
  This makes **urxvt-mld** call **[mlockall](https://linux.die.net/man/2/mlockall)** (2) on itself. This locks **urxvt-mld** in RAM and prevents it from being swapped out to disk, at the cost of consuming a lot more memory on most operating systems.
  
  Note: In order to use this feature, your system administrator must have set your user's RLIMIT_MEMLOCK to a size greater than or equal to the size of the **urxvt-mld** binary (or to unlimited). See */etc/security/limits.conf* .
  
  Note 2: There is a known bug in glibc (possibly fixed in 2.8 and later versions) where calloc returns non-zeroed memory when mlockall is in effect. If you experience crashes or other odd behaviour while using --mlock, try it without it.

## Examples

This is a useful invocation of **urxvt-mld** in a *.xsession* -style script:

```
urxvt-mld -q -f -o
```

This waits till the control socket is available, opens the current display and forks into the background. When you log-out, the server is reset and **urxvt-mld** is killed.

## Environment

**RXVT_SOCKET**

: Both **urxvt-mlc** and **urxvt-mld** use the environment variable *RXVT_SOCKET* to create a listening socket and to contact the urxvt-mld, respectively. If the variable is missing then *$HOME* */.urxvt/urxvtd-<nodename>* is used.

**DISPLAY**
: Only used when the "--opendisplay" option is specified. Must contain a valid X display name.

## See Also

**[urxvt-ml](https://linux.die.net/man/7/urxvt-ml)** (7), **[urxvt-mlc](https://linux.die.net/man/1/urxvt-mlc)** (1)

## Referenced By

**[urxvt-ml](https://linux.die.net/man/1/urxvt-ml)** (1)