---
title: innxbatch(8) - Linux man pagetemu
source: "https://linux.die.net/man/8/innxbatch"
---

# innxbatch(8) - Linux man page

## Name

innxbatch - send xbatched Usenet articles to a remote NNTP server

## Synopsis

*innxbatch* [ **-D** ] [ **-t** *timeout* ] [ **-T** *timeout* ] [ **-v** ] *host file* ...

## Description

*Innxbatch* connects to the NNTP server at the specified *host* and sends it the specified xbatch files, using the XBATCH extension to the NNTP protocol. It is normally invoked by a script run out of ***[cron](https://linux.die.net/man/8/cron)** (8)* that uses ***[shlock](https://linux.die.net/man/1/shlock)** (1)* to lock the host name, followed by a ***[ctlinnd](https://linux.die.net/man/8/ctlinnd)** (8)* command to flush the batchfile.

Each file is removed after it has been successfully transferred.

If a communication error such as a ***[write](https://linux.die.net/man/2/write)** (2)* failure, or an unexpected reply from the remote server occurs, *innxbatch* will stop sending and leave all remaining files untouched for later retry.

## Options

**-t seconds**
: *Innxbatch* normally blocks until the connection is made. To specify a timeout on how long to try to make the connection, use the ''-t'' flag.

**-T seconds**
: To specify the total amount of time that should be allowed for article transfers, use the ''-T'' flag.  
  The default is to wait until an I/O error occurs, or all the articles have been transferred. If the ''-T'' flag is used, the time is checked just before each article is started; it will not abort a transfer that is in progress.

**-v**
: Upon exit, *innxbatch* reports transfer and CPU usage statistics via ***[syslog](https://linux.die.net/man/3/syslog)** (3)* . If the ''-v'' flag is used, they will also be printed on the standard output.

**-D**
: Use the ''-D'' flag to print debugging information on standard error. This will show the protocol transactions between *innxbatch* and the NNTP server on the remote host.

## Examples

A sample ***[newsfeeds](https://linux.die.net/man/5/newsfeeds)** (5)* entry to produce appropriate xbatch files (thanks to Karsten Leipold <[poldi@dfn.de](mailto:poldi@dfn.de)>):

```
nase\
  :*\
  :Tc,Wnb\
  :/batcher \
     -p "( >\
     /nase.\$\$)" \
     nase.do.main
```

A sample script to invoke ***innxbatch** (8)* is:

```
#!/bin/sh
  ##  SH script to send xbatches for a site, wrapped around innxbatch
  ##  Invocation:
  ##     sendxbatches.sh <sitename> <hostname> <xbatch file name> ...
  if [ $# -le 3 ]
  then
    echo "usage: $0 <sitename> <hostname> <xbatch file name>"
    exit 1
  fi
  . <pathbin in inn.conf>/innshellvars
  site="$1"; host="$2"; shift; shift
  ctlinnd flush "$site" \
  && sleep 5 \
  && exec $NEWSBIN/innxbatch -v -D "$host" $*
```

## History

Written by Stefan Petri <[petri@ibr.cs.tu-bs.de](mailto:petri@ibr.cs.tu-bs.de)>, modelled after ***[innxmit](https://linux.die.net/man/8/innxmit)** (8)* and the XBATCH patch for the nntp reference implementation.

## See Also

***[ctlinnd](https://linux.die.net/man/8/ctlinnd)** (8)* , ***[inn.conf](https://linux.die.net/man/5/inn.conf)** (5)* , ***[innd](https://linux.die.net/man/8/innd)** (8)* , ***[innxmit](https://linux.die.net/man/8/innxmit)** (8)* , ***[newsfeeds](https://linux.die.net/man/5/newsfeeds)** (5)* , ***[nntpsend](https://linux.die.net/man/8/nntpsend)** (8)* , ***[shlock](https://linux.die.net/man/1/shlock)** (1)* . '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEPja8WJOhar6DG-S0jVlTVk&pixel=true) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d1325853-6718-4d09-a2de-c0663987e7a8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d1325853-6718-4d09-a2de-c0663987e7a8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/20150c20000/210c032e-44d8-4a52-a316-4f8aa788e4a5_1000x1000.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/20150c20000/210c032e-44d8-4a52-a316-4f8aa788e4a5_1000x1000.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSXT6ocyzGODPJg1bna6KCWuyIo69X_TZdYVrbJeyMl023Pha79BTz3-N-P1HZpwRfmDsFng2VTDjvHk0m3uhS3v-DvsQ)