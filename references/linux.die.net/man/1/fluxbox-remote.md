---
title: fluxbox-remote(1) - Linux man page
source: "https://linux.die.net/man/1/fluxbox-remote"
---

# fluxbox-remote(1) - Linux man page

## Name

fluxbox-remote - command line access to key commands for **[fluxbox](https://linux.die.net/man/1/fluxbox)** (1)

## Synopsis

**fluxbox-remote** *command*

## Description

***fluxbox-remote** (1)* is designed to allow scripts to execute most key commands from ***[fluxbox](https://linux.die.net/man/1/fluxbox)** (1)* . ***fluxbox-remote** (1)* will only work with ***[fluxbox](https://linux.die.net/man/1/fluxbox)** (1)* : its communications with ***[fluxbox](https://linux.die.net/man/1/fluxbox)** (1)* are not standardized in any way. It is recommended that a standards-based tool such as ***[wmctrl](https://linux.die.net/man/1/wmctrl)** (1)* be used whenever possible, in order for scripts to work with other window managers.

## Caveats

***fluxbox-remote** (1)* uses the X11 protocol to communicate with ***[fluxbox](https://linux.die.net/man/1/fluxbox)** (1)* . Therefore, it is possible for any user with access to the ***[x](https://linux.die.net/man/7/x)** (7)* server to use ***fluxbox-remote** (1)* . For this reason, several key commands have been disabled. Users should be aware of the security implications when enabling ***fluxbox-remote** (1)* , especially when using a forwarded ***[x](https://linux.die.net/man/7/x)** (7)* connection.

## Resources

session.screen0.allowRemoteActions: <boolean>

: This resource in ~/.fluxbox/init must be set to 'true' in order for ***fluxbox-remote** (1)* to function. Please read the **CAVEATS** first.

## Environment

In order to communicate with ***[fluxbox](https://linux.die.net/man/1/fluxbox)** (1)* , the DISPLAY environment variable must be set properly. Usually, the value should be ':0.0'.

## See Also

**[fluxbox](https://linux.die.net/man/1/fluxbox)** (1), **[fluxbox-keys](https://linux.die.net/man/5/fluxbox-keys)** (5), **[wmctrl](https://linux.die.net/man/1/wmctrl)** (1)