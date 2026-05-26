---
title: "openserunix(8): openser UNIX socket wrapper - Linux man page"
source: "https://linux.die.net/man/8/openserunix"
---

# openserunix(8) - Linux man page

## Name

openserunix - openser UNIX socket wrapper

## Synopsis

**openserunix path_to_socket**

## Description

**openserunix** is a wrapper for sending external commands **to OpenSER SIP server** via UNIX sockets interface.  
This is a binary alternative to the textual FIFO interface.

**openserunix** reads from standard input one **OpenSER** command along with its paramters (if any) and prints the response to standard output.

## Parameters

**path_to_socket**

: full path of the UNIX socket file used by OpenSER to receive the external commands

## Examples

An OpenSER commands consists in one ore more lines: first contains the command name enclosed between ":", the following lines containing the command parameters, one per line.

echo ":uptime:" | openserunix /tmp/openser.sock

## Authors

see **/usr/share/doc/openser/AUTHORS**

## See Also

****[openser](https://linux.die.net/man/8/openser)** (8),** **[openser.cfg](https://linux.die.net/man/5/openser.cfg)** (5), ****[openserctl](https://linux.die.net/man/8/openserctl)** (8)**

Full documentation on openser is available at [http://www.openser.org/](http://www.openser.org/).

Mailing lists:

```
users@openser.org - openser user community
devel@openser.org - openser development, new features and unstable version
```