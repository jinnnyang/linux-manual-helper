---
title: "grmid(1): - RMI activation system daemon - Linux man page"
source: "https://linux.die.net/man/1/grmid"
---

# grmid(1) - Linux man page

## Name

grmid - - RMI activation system daemon

## Synopsis

grmid [ *OPTIONS* ]...

## Description

**rmiregistry** starts a remote object registry on the current host. If no port number is specified, then port 1099 is used.

## Options

Activation process control:

**-port** *PORT*
: Port on which activation system is to be started.

**-restart**
: Restart activation system, clearing persistent naming database, if any.

**-stop**
: Stop activation system.

Persistence:
**-persistent**
: Make activation system persistent.

**-directory** *DIR*
: Directory in which to store persistent data.

Debugging:
**-verbose**
: Log binding events to standard out.

Standard options:
**-help**
: Print help text, then exit.

**-version**
: Print version number, then exit.

**-J** *OPTION*
: Pass argument to the Java runtime.

## Bugs

## See Also

**java** (1), ...

## Author