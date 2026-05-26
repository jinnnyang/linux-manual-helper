---
title: cvtbatch(8) - Linux man page
source: "https://linux.die.net/man/8/cvtbatch"
---

# cvtbatch(8) - Linux man page

## Name

cvtbatch - convert Usenet batch file to INN format

## Synopsis

*cvtbatch* [ **-w** *items* ]

## Description

*Cvtbatch* reads standard input as a sequence of lines, converts each line, and writes it to standard output. It is used to convert simple batchfiles that contain just the article name to INN batchfiles that contain additional information about each article.

Each line is taken as a storage API token indicating a Usenet article. (Only the first word of each line is parsed; anything following whitespace is ignored. Lines not starting with a valid token are also silently ignored.)

If the input file consists of a series of Message-ID's, then use ***[grephistory](https://linux.die.net/man/1/grephistory)** (1)* with the ' **'-s** '' flag piped into *cvtbatch* .

## Options

**-w**
: The ' **'-w** '' flag specifies how each output line should be written. The items for this flag should be chosen from the ''W'' flag items as specified in ***[newsfeeds](https://linux.die.net/man/5/newsfeeds)** (5)* . They may be chosen from the following set:

> ```
> b    Size of article in bytes
>     f    full pathname of article
>     m    article message-id
>     n    relative pathname of article
> ```

## History

Written by Rich $alz <[rsalz@uunet.uu.net](mailto:rsalz@uunet.uu.net)> for InterNetNews. This is revision 5909, dated 2002-12-03.

## See Also

***[grephistory](https://linux.die.net/man/1/grephistory)** (1)* , ***[inn.conf](https://linux.die.net/man/5/inn.conf)** (5)* , ***[newsfeeds](https://linux.die.net/man/5/newsfeeds)** (5)* .