---
title: "scanlogs(8): summarize INN log files - Linux man page"
source: "https://linux.die.net/man/8/scanlogs"
---

# scanlogs(8) - Linux man page

## Name

scanlogs - summarize INN log files.

## Synopsis

**scanlogs** [ **norotate** ]

## Description

*Scanlogs* summarizes the information recorded in the INN log files (see ***[newslog](https://linux.die.net/man/5/newslog)** (5)* ). By default, it also rotates and cleans out the logs. It is normally invoked by the ***[news.daily](https://linux.die.net/man/8/news.daily)** (8)* script.

## Keywords

The following keywords are accepted:

*norotate*
: Using this keyword disables the rotating and cleaning aspect of the log processing: the logs files are only scanned for information and no contents are altered.

If *scanlogs* is invoked more than once a day, the ''norotate'' keyword should be used to prevent premature log cleaning.

## History

Written by Landon Curt Noll <[chongo@toad.com](mailto:chongo@toad.com)> and Rich $alz <[rsalz@uunet.uu.net](mailto:rsalz@uunet.uu.net)> for InterNetNews. This is revision 309, dated 1998-01-28.

## See Also

***[innd](https://linux.die.net/man/8/innd)** (8)* , ***[newslog](https://linux.die.net/man/5/newslog)** (5)* , ***[news.daily](https://linux.die.net/man/8/news.daily)** (8)* , ***[nnrpd](https://linux.die.net/man/8/nnrpd)** (8)* .

## Referenced By

**[inn.conf](https://linux.die.net/man/5/inn.conf)** (5), **[innreport](https://linux.die.net/man/8/innreport)** (8), **[tally.control](https://linux.die.net/man/8/tally.control)** (8), **[writelog](https://linux.die.net/man/8/writelog)** (8)