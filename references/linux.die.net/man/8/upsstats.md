---
title: "upsstats.cgi(8): Web-based UPS status viewer - Linux man pagetemu"
source: "https://linux.die.net/man/8/upsstats.cgi"
---

# upsstats.cgi(8) - Linux man page

## Name

upsstats.cgi - Web-based UPS status viewer

## Synopsis

**upsstats.cgi**

: 
  **Note**
  
  As a CGI program, this should be invoked through your web server. If you run it from the command line, it will either complain about unauthorized access or spew a bunch of HTML at you.

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESENk8o_gqr2ILJedgxLnlAWg&pixel=true) ![https://img.kwcdn.com/product/fancy/ee389262-f15c-4cf4-9379-d51f74e9f07f.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/ee389262-f15c-4cf4-9379-d51f74e9f07f.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/ce05a21b5e54419d92b5154c020d5473-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/ce05a21b5e54419d92b5154c020d5473-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/3479c51c64e9415692967e14534f0f12-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/3479c51c64e9415692967e14534f0f12-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d65267f2-19b1-4626-8181-a16625620d7f.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d65267f2-19b1-4626-8181-a16625620d7f.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRi6lL3d-Q12yp9ABx0Br4V5vfIfE_LSJG-UIMXQd-goy_H-128-3_XWzVS7hmRNJiPdbAdu1Xj-bcJ8pgpinAJsbbCVQ)

**upsstats.cgi** uses template files to build web pages containing status information from UPS hardware. It can repeat sections of those template files to monitor several UPSes simultaneously, or focus on a single UPS.

These templates can also include references to **[upsimage.cgi](https://linux.die.net/man/8/upsimage.cgi)** (8) for graphical displays of battery charge levels, voltage readings, and the UPS load.

## Access Control

upsstats will only talk to **[upsd](https://linux.die.net/man/8/upsd)** (8) servers that have been defined in your **[hosts.conf](https://linux.die.net/man/5/hosts.conf)** (5). If it complains that "Access to that host is not authorized", check that file first.

## Templates

The web page that is displayed is actually a template containing commands to upsstats which are replaced by status information. The default file used for the overview is upsstats.html.

When monitoring a single UPS, the file displayed is upsstats-single.html.

The format of these files, including the possible commands, is documented in **[upsstats.html](https://linux.die.net/man/5/upsstats.html)** (5).

## Files

**[hosts.conf](https://linux.die.net/man/5/hosts.conf)** (5), **[upsstats.html](https://linux.die.net/man/5/upsstats.html)** (5), upsstats-single.html

## See Also

**[upsimage.cgi](https://linux.die.net/man/8/upsimage.cgi)** (8)

**Internet resources:**

The NUT (Network UPS Tools) home page: [http://www.networkupstools.org/](http://www.networkupstools.org/)

## Referenced By

**[nutupsdrv](https://linux.die.net/man/8/nutupsdrv)** (8), **[upsmon](https://linux.die.net/man/8/upsmon)** (8)