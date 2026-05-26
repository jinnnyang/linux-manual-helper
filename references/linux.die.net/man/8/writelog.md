---
title: "writelog(8): add entry to INN log file - Linux man page"
source: "https://linux.die.net/man/8/writelog"
---

# writelog(8) - Linux man page

## Name

writelog - add a entry to an INN log file.

## Synopsis

**writelog** *name text...*

## Description

The *writelog* script is used to write a log entry or send it as mail. The *name* parameter specifies the name of the log file where the entry should be written. If it is the word ''mail'' then the entry is mailed to the news administrator, *<USER specified with --with-news-master at configure>* . The data that is written or sent consists of the *text* given on the command line, followed by standard input indented by four spaces. ***[shlock](https://linux.die.net/man/1/shlock)** (1)* is used to avoid simultaneous updates to a single log file.

## History

Written by Landon Curt Noll <[chongo@toad.com](mailto:chongo@toad.com)> and Rich $alz <[rsalz@uunet.uu.net](mailto:rsalz@uunet.uu.net)> for InterNetNews. This is revision 5909, dated 2002-12-03.

## See Also

***[innd](https://linux.die.net/man/8/innd)** (8)* , ***[innstat](https://linux.die.net/man/8/innstat)** (8)* , ***[news.daily](https://linux.die.net/man/8/news.daily)** (8)* , ***[newslog](https://linux.die.net/man/5/newslog)** (5)* , ***[nnrpd](https://linux.die.net/man/8/nnrpd)** (8)* , ***[scanlogs](https://linux.die.net/man/8/scanlogs)** (8)* .

## Referenced By

**[innreport](https://linux.die.net/man/8/innreport)** (8), **[tally.control](https://linux.die.net/man/8/tally.control)** (8)