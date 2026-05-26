---
title: "opensipsunix(8): opensips UNIX socket wrapper - Linux man page"
source: "https://linux.die.net/man/8/opensipsunix"
---

# opensipsunix(8) - Linux man page

## Name

opensipsunix - opensips UNIX socket wrapper

## Synopsis

**opensipsunix path_to_socket**

## Description

**opensipsunix** is a wrapper for sending external commands **to OpenSIPS server** via UNIX sockets interface.  
This is a binary alternative to the textual FIFO interface.

**opensipsunix** reads from standard input one **OpenSIPS** command along with its paramters (if any) and prints the response to standard output.

## Parameters

**path_to_socket**

: full path of the UNIX socket file used by OpenSIPS to receive the external commands

## Examples

An OpenSIPS commands consists in one ore more lines: first contains the command name enclosed between ":", the following lines containing the command parameters, one per line.

echo ":uptime:" | opensipsunix /tmp/opensips.sock

## Authors

see **/usr/share/doc/opensips/AUTHORS**

## See Also

****[opensips](https://linux.die.net/man/8/opensips)** (8),** **[opensips.cfg](https://linux.die.net/man/5/opensips.cfg)** (5), ****[opensipsctl](https://linux.die.net/man/8/opensipsctl)** (8)**

Full documentation on opensips is available at [http://www.opensips.org/](http://www.opensips.org/).

Mailing lists:

```
users@opensips.org - opensips user community
devel@opensips.org - opensips development, new features and unstable version
```