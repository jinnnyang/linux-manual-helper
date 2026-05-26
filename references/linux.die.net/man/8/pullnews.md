---
title: pullnews(8) - Linux man pagetemutemu
source: "https://linux.die.net/man/8/pullnews"
---

# pullnews(8) - Linux man page

## Name

pullnews - a perl script for pulling news from one news machine and feeding it to another.

## Synopsis

*pullnews* [ **-c** *config* ] [ **-g** *groups* ] [ **-h** ] [ **-p** *port* ] [ **-q** ] [ **-r** *file* ] [ **-s** *downstream-server* ] [ remote-server ... ]

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESELBX0Lgk4f9eYWCVFL-HoaI&pixel=true) ![https://img.kwcdn.com/product/temu-avi/image-crop/e48a8d17-7b4f-4ab4-bd33-1eb91bd1576d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/temu-avi/image-crop/e48a8d17-7b4f-4ab4-bd33-1eb91bd1576d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/f2215851-fa6e-469a-afe2-80f4d8f186b9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/f2215851-fa6e-469a-afe2-80f4d8f186b9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)

*pullnews* is run as a regular user process. It reads a config file in the users home directory (normally called *.pullnews* ) and connects to the upstream servers defined in there as a reader client. You may specifiy hostnames on the command line to limit the set of remote hosts it connects to, but each host must be listed in the *.pullnews* file.

For each server it connects to it pulls over articles and feeds them to the downstream (local) server via the IHAVE (feeder) NNTP command. This means the computer *pullnews* is run on must have feeding access to the downstream news host.

*pullnews* is designed for very small sites and is not meant for reverse-feeding large feeds.

You must have Graham Barr's Net::NNTP perl module installed on your system. This is part of the libnet bundle and can be found on CPAN or from Graham's site [http://www.connect.net/gbarr/](http://www.connect.net/gbarr/)

## Options

**-c**
: Normally the config file is stored in $HOME/.pullnews for the user running the *pullnews* program. The '' **-c** '' flag lets you change that.

**-g**
: The '' **-g** '' flag specifies a collection of groups to get. The value must be a single argument with commas between group names. Each group must be defined in the config file. Only the remote hosts that carry those groups will be contacted.

**-h**
: The '' **-h** '' flag just prints usage.

**-p**
: The '' **-p** '' flag can be used to change connecting port other than 119.

**-q**
: The '' **-q** '' flag can be used to make things run more quietly.

**-r**
: The '' **-r** '' flag tells *pullnews* to create an rnews-compatible file, instead of feeding article.

**-s**
: Normally *pullnews* will feed the articles it retrieves to the news server running on '' **localhost** ''. The '' **-s** '' flag lets you change that.

## Config File

The config file for *pullnews* is a series of sets of lines describing the upstream hosts to connect to and the newsgroups to get articles from. A host line has no leading white space and just has the name of the host to connect to. Group lines com after a host line and have leading white space followed by the group name.

*pullnews* will update the config file to include the time the group was last checked and the highest numbered article successfully retrieved and transfered to the downstream server.

A sample configuration file might look like:

> ```
> # Format group date high
> data.pa.vix.com
>         rec.bicycles.racing 908086612 783
>         rec.humor.funny 908086613 18
>         comp.programming.threads
> nnrp.vix.com
>         comp.std.lisp
> ```

The group entries for the two rec.* groups have been updated by an earlier run by *pullnews* .

## History

pullnews was written by James Brister for INN. This is revision 1.2.2.1, dated 2000/04/13.

## Bugs

*pullnews* is very simple and is lacking in more sophisticated features (like killing articles based on user-defined conditions) that better pull feeder most certainly have. It also doesn't keep or log much detail on articles transferred.

Due to a limitation in the Net::NNTP perl module, one of the functions in there is redefined inside the *pullnews* source. A future release of the libnet packages will fix that.

## See Also

***[ctlinnd](https://linux.die.net/man/8/ctlinnd)** (8)* , ***[inn.conf](https://linux.die.net/man/5/inn.conf)** (5)* , ***[innd](https://linux.die.net/man/8/innd)** (8)* , ***[newsfeeds](https://linux.die.net/man/5/newsfeeds)** (5)* , ***[shlock](https://linux.die.net/man/1/shlock)** (1)* . '9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESELBX0Lgk4f9eYWCVFL-HoaI&pixel=true) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)