---
title: "overchan(8): update news overview database - Linux man page"
source: "https://linux.die.net/man/8/overchan"
---

# overchan(8) - Linux man page

## Name

overchan - update the news overview database

## Synopsis

**overchan** [ **file** ... ]

## Description

*Overchan* reads article data from *files* or standard input if none are specified. (A single dash in the file list means to read standard input.) It uses this information to update the news overview database. *Overchan* was originally designed to be used by InterNetNews or the C News ''mkov'' packages to update the database as the articles come in. For current INN, the database is stored in a selected overview method. This can be done within ***[innd](https://linux.die.net/man/8/innd)** (8)* itself, but ***overchan** (8)* can be used instead, if *<useoverchan* in inn.conf> is ''true'' and appropriate setup is done in *newsfeeds* , for example:

> overview!:*:Tc,WnteO:<pathbin in inn.conf>/overchan

*Overchan* input data consists of a line of text, separated into four parts by a space. The first part is a token for the article. The second part is time when the article was received. The third part is time when the article will be expired (which represents the Expires header). The fourth part is the data to be stored.

The data in the overview files should be expired by running ***[expireover](https://linux.die.net/man/8/expireover)** (8)* . This is normally done by adding the ''expireover'' flag to the ***[news.daily](https://linux.die.net/man/8/news.daily)** (8)* invocation.

## History

Written by Rob Robertson <[rob@violet.berkeley.edu](mailto:rob@violet.berkeley.edu)> and Rich $alz <[rsalz@uunet.uu.net](mailto:rsalz@uunet.uu.net)> for InterNetNews. This is revision 5909, dated 2002-12-03.

## See Also

***[expireover](https://linux.die.net/man/8/expireover)** (8)* , ***[inn.conf](https://linux.die.net/man/5/inn.conf)** (5)* , ***[news.daily](https://linux.die.net/man/8/news.daily)** (8)* , ***[newsfeeds](https://linux.die.net/man/5/newsfeeds)** (5)* .