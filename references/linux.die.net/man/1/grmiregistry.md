---
title: "grmiregistry(1): - Remote object registry - Linux man page"
source: "https://linux.die.net/man/1/grmiregistry"
---

# grmiregistry(1) - Linux man page

## Name

grmiregistry - - Remote object registry

## Synopsis

grmiregistry [ *OPTIONS* ]... *PORT*

## Description

**grmiregistry** starts a remote object registry on the current host. If no port number is specified, then port 1099 is used.

## Options

Registry process control:

**-restart**
: Restart RMI naming service, clearing persistent naming database, if any.

**-stop**
: Stop RMI naming service.

Persistence:
**-persistent**
: Make RMI naming service persistent.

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