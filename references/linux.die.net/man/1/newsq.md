---
title: "newsq(1): view leafnode news queue - Linux man page"
source: "https://linux.die.net/man/1/newsq"
---

# newsq(1) - Linux man page

## Name

newsq - view the leafnode news queue

## Synopsis

**newsq** [ **-f** ]

## Description

**newsq** outputs a summary of news that is in leafnode's out.going queue (or failed.postings directory, with **-f** ). The out.going queue contains news that has been posted locally on your site and has not yet been uploaded to the upstream news server. The failed.postings directory contains news articles that have been rejected by upstream servers -- these will not be retried automatically. You can hoewver move them to the out.going queue manually -- with the ***[mv](https://linux.die.net/man/1/mv)** (1)* command -- to have fetchnews retry them the next time. This is useful if the posting failed because the upstream server had temporary difficulties.

The queue is printed in the order it is read from the disk. The output is not explicitly sorted. (This matches GNU "ls -U" behaviour.)

## Options

**-f**
: print the contents of the failed.postings directory instead. This option was introduced with leafnode v1.9.20.

## Author

This manual page was written by Joey Hess, for the Debian GNU/Linux system.

It was amended to by Matthias Andree.

## Referenced By

**[fetchnews](https://linux.die.net/man/8/fetchnews)** (8), **[leafnode](https://linux.die.net/man/8/leafnode)** (8)