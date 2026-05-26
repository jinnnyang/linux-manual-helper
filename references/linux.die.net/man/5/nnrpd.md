---
title: nnrpd.track(5) - Linux man page
source: "https://linux.die.net/man/5/nnrpd.track"
---

# nnrpd.track(5) - Linux man page

## Name

nnrpd.track - file to specify hosts to be tracked by nnrpd.

## Description

This file, which is located in *<pathetc* in inn.conf>, specifies which hosts are to have their activities recorded during an *nnrpd* session. The *nnrpd* server reads it when first spawned by *innd* , provided *readertrack* in *inn.conf* is true; otherwise this file is not used.

Entries consist of one host specification per line, each line having two fields, separated by a colon:

> ```
> host:identity
> ```

The first field is either the FQDN of a host, or a domain name (in the form *.domain.com).

The second field is simply a segment of text which may be used to more easily identify the client, typically an e-mail address or other identifying mark.

For example:

> ```
> nasty.foo.com:nasty@foo.com
> *.bar.com:VeryNastyClient
> ```

Written by Steve Carrie <[stephenc@uk.uu.net](mailto:stephenc@uk.uu.net)> for InterNetNews. This is revision 5909, dated 2002-12-03.

## See Also

***[inn.conf](https://linux.die.net/man/5/inn.conf)** (5)* , ***[innd](https://linux.die.net/man/8/innd)** (8)* , ***[newsfeeds](https://linux.die.net/man/5/newsfeeds)** (5)* , ***[nnrpd](https://linux.die.net/man/8/nnrpd)** (8)* ,