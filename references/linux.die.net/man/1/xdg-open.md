---
title: xdg-open(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/xdg-open"
---

# xdg-open(1) - Linux man page

## Name

xdg-open - opens a file or URL in the user's preferred application

## Synopsis

**xdg-open** { *file URL* }

**xdg-open** { **--help --manual --version** }

## Description

xdg-open opens a file or URL in the user's preferred application. If a URL is provided the URL will be opened in the user's preferred web browser. If a file is provided the file will be opened in the preferred application for files of that type. xdg-open supports file, ftp, http and https URLs.

xdg-open is for use inside a desktop session only. It is not recommended to use xdg-open as root.

## Options

**--help**

Show command synopsis.
**--manual**
: Show this manualpage.

**--version**
: Show the xdg-utils version information.

## Exit Codes

An exit code of 0 indicates success while a non-zero exit code indicates failure. The following failure codes can be returned:

**1**

Error in command line syntax.

**2**

One of the files passed on the command line did not exist.

**3**

A required tool could not be found.

**4**

The action failed.

## Examples

```
xdg-open 'http://www.freedesktop.org/'
```

Opens the Freedesktop.org website in the user's default browser

```
xdg-open /tmp/foobar.png
```

Opens the PNG image file /tmp/foobar.png in the user's default image viewing application.

## Author

Kevin Krammer, Jeremy White.  
<[kevin.krammer@gmx.at](mailto:kevin.krammer@gmx.at)>  
<[jwhite@codeweavers.com](mailto:jwhite@codeweavers.com)>

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEFF7lPMAkG9fX9oL81zvyHI&pixel=true) ![https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRCww8mFPeaGk8IMnxiqVZqEbebnwFGenrpOwpVmDtoMBM6XEug42TUeYTjp9zEyzfqIcYVUKwqpF69ZQkWPWSrl8PrUQ)