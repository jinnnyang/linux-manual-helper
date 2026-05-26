---
title: "urxvt-mlc(1): control urxvt-mld daemon - Linux man page"
source: "https://linux.die.net/man/1/urxvt-mlc"
---

# urxvt-mlc(1) - Linux man page

## Name

urxvt-mlc - control the urxvt-mld daemon

## Synopsis

**urxvt-mlc** [same options as for urxvt-ml]

## Description

This manpage describes the **urxvt-mlc** client program. It connects to the **urxvt-mld** daemon and requests a new terminal window. It takes the same arguments as the **urxvt-ml** program. The environment will also be respected. Currently, it always returns immediately after contacting the daemon.

## Options

All options that are valid for **urxvt-ml** are valid for **urxvt-mlc** , too. Please note that options are interpreted in the context of the daemon process. However, as current working directory, process environment and any file descriptor (e.g. for "-pty-fd") are preserved, this rarely makes a difference.

## Exit Status

If everything went well, urxvt-mlc returns with an exit status of 0. If contacting the daemon fails, it exits with the exit status 2. In all other error cases it returns with status 1.

This can be used to implement auto-starting behaviour, by checking for an exit status of 2, running "urxvt-mld -f -q" and retrying the call to urxvt-mlc, like this:

```
#!/bin/sh
urxvt-mlc "$@"
if [ $? -eq 2 ]; then
   urxvt-mld -q -o -f
   urxvt-mlc "$@"
fi
```

## Environment

All environment variables of the current process will be made available to the new instance, and will be interpreted as if **urxvt-ml** were started directly.

**RXVT_SOCKET**
: Both urxvt-mlc and urxvt-mld use the environment variable *RXVT_SOCKET* to create a listening socket and to contact the urxvt-mld, respectively. If the variable is missing, *$HOME* */.urxvt/urxvtd-<nodename>* is used. The variable must specify the absolute path of the socket to create.

## See Also

**[urxvt-ml](https://linux.die.net/man/7/urxvt-ml)** (7), **[urxvt-mld](https://linux.die.net/man/1/urxvt-mld)** (1)

## Referenced By

**[urxvt-ml](https://linux.die.net/man/1/urxvt-ml)** (1)