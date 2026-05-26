---
title: pidstatd(1) - Linux man page
source: "https://linux.die.net/man/1/pidstatd"
---

# pidstatd(1) - Linux man page

## Name

pidstatd - Determine if process ID is running for Perl IPC::Locker

## Synopsis

**pidstatd** [ **--help** ] [ **--port=** *port* ] [ **--version** ]

## Description

Pidstatd will start a UDP daemon. The daemon responds to requests that contain a PID with a packet indicating the PID and if the PID currently exists.

The Perl IPC::Locker package optionally uses this daemon to break locks for PIDs that no longer exists.

## Arguments

--help

: Displays this message and program version and exits.

--nofork
: For debugging, prevents the daemon from creating additional processes and from going into the background. This allows messages to appear on stdout, and ctrl-C to stop the daemon.

--port
: Specifies the port number to be used.

--version
: Displays program version and exits.

## Performance

As pidstatd is a UDP daemon, some requests may be dropped by the operating system, but this assists in graceful degradation under heavy loads. Pidstatd has been tested to perform well handling to above 13,000 requests per second on a 2GHz AMD Operton server.

## Distribution

The latest version is available from CPAN and from <[http://www.veripool.org/](http://www.veripool.org/)>.

Copyright 2002-2009 by Wilson Snyder. This package is free software; you can redistribute it and/or modify it under the terms of either the GNU Lesser General Public License Version 3 or the Perl Artistic License Version 2.0.

## Authors

Wilson Snyder <[wsnyder@wsnyder.org](mailto:wsnyder@wsnyder.org)>

## See Also

IPC::Locker, IPC::PidStat, pidstat, pidwatch