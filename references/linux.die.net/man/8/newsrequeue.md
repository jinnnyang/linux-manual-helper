---
title: "newsrequeue(8): rewrite batchfiles - Linux man page"
source: "https://linux.die.net/man/8/newsrequeue"
---

# newsrequeue(8) - Linux man page

## Name

newsrequeue - tool to rewrite batchfiles.

## Synopsis

**newsrequeue** [ **-a** *active* ] [ **-h** *history* ] [ **-n** *newsfeeds* ] [ *input* ]

## Description

*Newsrequeue* can be used to rewrite batchfiles after a system crash. It reads from the specified *input* file, or standard input if no file is specified. Each line should look like an *innd* log entry. It parses entries for accepted articles, looks up the Message-ID in the history database to get the filename, and then scans the list of sites.

## Options

**-a**
: To specify alternate locations for the active file, use the '' **-a** '' flag.

**-n**
: Use the '' **-n** '' flag to specify an alternate location for the ***newsfeeds** (8)* file.

**-h**
: Use the '' **-h** '' flag to specify a different location for the history database,

## History

Written by Rich $alz <[rsalz@uunet.uu.net](mailto:rsalz@uunet.uu.net)> for InterNetNews. This is revision 1.4.2.1, dated 2000/08/20.

## See Also

***[active](https://linux.die.net/man/5/active)** (5)* , ***[ctlinnd](https://linux.die.net/man/8/ctlinnd)** (8)* , ***[dbz](https://linux.die.net/man/3/dbz)** (3)* , ***[filechan](https://linux.die.net/man/8/filechan)** (8)* , ***[history](https://linux.die.net/man/5/history)** (5)* , ***[inn.conf](https://linux.die.net/man/5/inn.conf)** (5)* , ***[innd](https://linux.die.net/man/8/innd)** (8)* , ***[newsfeeds](https://linux.die.net/man/5/newsfeeds)** (5)* , ***[makehistory](https://linux.die.net/man/8/makehistory)** (8)* .