---
title: "innreport(8): summarize INN log files - Linux man page"
source: "https://linux.die.net/man/8/innreport"
---

# innreport(8) - Linux man page

## Name

innreport - summarize INN log files.

## Synopsis

innreport -f innreport.conf [ -[no]options ] [ logfiles ]

## Description

*Innreport* is a ***[perl](https://linux.die.net/man/1/perl)** (1)* script that summarizes INN log files. It is normally invoked by ***[scanlogs](https://linux.die.net/man/8/scanlogs)** (8)* . Supported programs are ***[innd](https://linux.die.net/man/8/innd)** (8)* , ***[innfeed](https://linux.die.net/man/1/innfeed)** (1)* , ***[innxmit](https://linux.die.net/man/8/innxmit)** (8)* , *nntplink, **[nnrpd](https://linux.die.net/man/8/nnrpd)** (8)* , ***[batcher](https://linux.die.net/man/8/batcher)** (8)* , ***[rnews](https://linux.die.net/man/1/rnews)** (1)* , ***crosspost** (8)* and a few others.

## Options

There are lots of 'em. Run innreport with ''-h'' or ''-help'' to get full details.

## History

Written by Fabien Tassin <[fta@sofaraway.org](mailto:fta@sofaraway.org)> for InterNetNews. This is revision 4320, dated 2001-01-12.

## See Also

***[innd](https://linux.die.net/man/8/innd)** (8)* , ***innfeed** (8)* , ***[innxmit](https://linux.die.net/man/8/innxmit)** (8)* , ***[news.daily](https://linux.die.net/man/8/news.daily)** (8)* , ***[newslog](https://linux.die.net/man/5/newslog)** (5)* , ***[nnrpd](https://linux.die.net/man/8/nnrpd)** (8)* , ***[scanlogs](https://linux.die.net/man/8/scanlogs)** (8)* , ***[writelog](https://linux.die.net/man/8/writelog)** (8)* .

## Referenced By

**[inn.conf](https://linux.die.net/man/5/inn.conf)** (5)