---
title: ftpscrub(8) - Linux man page
source: "https://linux.die.net/man/8/ftpscrub"
---

# ftpscrub(8) - Linux man page

## Name

ftpscrub - scrub the proftpd scoreboard file of stale entries

## Synopsis

**ftpscrub**

## Description

The **ftpscrub** command provides a way to scrub the scoreboard file on demand, at times which suit the site best. This should be run periodically on sites which run proftpd in *inetd* mode.

## Options

**-h,--help**

Display a short usage description, including all available options.
**-f,--file** *scoreboard-file*
: Specify the full path to proftpd's run-time scoreboard file (configured via the **ScoreboardFile** directive in *proftpd.conf* ). If proftpd's default directory has been changed via this directive, **ftpscrub** must either be recompiled, or this option must be used in order to find proftpd's scoreboard.

**-v,--verbose**
: Reports additional information while scrubbing the scoreboard.

## Files

**/usr/sbin/ftpscrub  
/var/run/proftpd/proftpd.scoreboard**

## Authors

ProFTPD is written and maintained by a number of people, full credits can be found on **[http://www.proftpd.org/credits.html](http://www.proftpd.org/credits.html)**

## See Also

****inetd** (8),** **[ftp](https://linux.die.net/man/1/ftp)** (1), ****[proftpd](https://linux.die.net/man/8/proftpd)** (8),** **[ftpwho](https://linux.die.net/man/1/ftpwho)** (1), ****[ftpcount](https://linux.die.net/man/1/ftpcount)** (1)**

Full documentation on ProFTPD, including configuration and FAQs, is available at **[http://www.proftpd.org/](http://www.proftpd.org/)**

For help/support, try the ProFTPD mailing lists, detailed on **[http://www.proftpd.org/lists.html](http://www.proftpd.org/lists.html)**

Report bugs at **[http://bugs.proftpd.org/](http://bugs.proftpd.org/)**