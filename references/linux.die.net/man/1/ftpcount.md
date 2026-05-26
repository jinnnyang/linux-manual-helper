---
title: ftpcount(1) - Linux man page
source: "https://linux.die.net/man/1/ftpcount"
---

# ftpcount(1) - Linux man page

## Name

ftpcount - show current number of connections for each proftpd server configuration

## Synopsis

**ftpcount**

## Description

The **ftpcount** command shows the current number of connections per server and virtualhost/anonymous configuration defined in the proftpd.conf file. Connections spawned by inetd are counted separately from those created by a master proftpd *standalone* server.

## Options

**-h,--help**

Display a short usage description, including all available options.
**-f,--file** *scoreboard-file*
: Specify the full path to proftpd's run-time scoreboard file (configured via the **ScoreboardFile** directive in *proftpd.conf* ). If proftpd's default directory has been changed via this directive, **ftpcount** must either be recompiled or this option must be used in order to find proftpd's scoreboard.

**-S,--server** *server-name*
: Specify the ServerName for a specific virtual host. If used, *ftpcount* will only show the session count for the given virtual host.

## Files

**/usr/bin/ftpcount  
/var/run/proftpd/proftpd.scoreboard**

## Authors

ProFTPD is written and maintained by a number of people, full credits can be found on **[http://www.proftpd.org/credits.html](http://www.proftpd.org/credits.html)**

## See Also

****inetd** (8),** **[ftp](https://linux.die.net/man/1/ftp)** (1), ****[proftpd](https://linux.die.net/man/8/proftpd)** (8),** **[ftpwho](https://linux.die.net/man/1/ftpwho)** (1), ****[ftptop](https://linux.die.net/man/1/ftptop)** (1),** **[ftpshut](https://linux.die.net/man/8/ftpshut)** (8)

Full documentation on ProFTPD, including configuration and FAQs, is available at **[http://www.proftpd.org/](http://www.proftpd.org/)**

For help/support, try the ProFTPD mailing lists, detailed on **[http://www.proftpd.org/lists.html](http://www.proftpd.org/lists.html)**

Report bugs at **[http://bugs.proftpd.org/](http://bugs.proftpd.org/)**

## Referenced By

**[ftpdctl](https://linux.die.net/man/8/ftpdctl)** (8), **[ftpscrub](https://linux.die.net/man/8/ftpscrub)** (8)