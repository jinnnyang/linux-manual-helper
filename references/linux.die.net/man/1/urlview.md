---
title: "urlview(1): URL extractor/launcher - Linux man pagetemu"
source: "https://linux.die.net/man/1/urlview"
---

# urlview(1) - Linux man page

## Name

urlview - URL extractor/launcher

## Synopsis

**urlview** *filename* [ *filename* ... ]

## Description

**urlview** is a screen oriented program for extracting URLs from text files and displaying a menu from which you may launch a command to view a specific item.

## Configuration

**urlview** attempts to read *~/.urlview* upon startup. If this file doesn't exist, it will try to read a system wide file in */etc/urlview.conf* . There are two configuration commands (order does not matter):

REGEXP *regexp*
: **urlview** uses a regular expression to extract URLs from the specified text files. \r, \t, \n and \f are all converted to their normal **[printf](https://linux.die.net/man/3/printf)** (3) meanings. The default REGEXP is:

```
(((https?|ftp|gopher)://|(mailto|file|news):)[^' <>"]+|(www|web|w3).[-a-z0-9.]+)[^' .,;<>":]
```
COMMAND *command*
: 
  If the specified command contains a **%s** , it will be subsituted with the URL that was requested, otherwise the URL is appended to the COMMAND string. The default COMMAND is:
  
  url_handler.sh %s

**Note:** You should *never* put single quotes around the **%s** . **urlview** does this for you, and also makes sure that single quotes eventually showing up inside the URL are handled properly. (Note that this shouldn't happen with the default regular expression, which explicitly excludes single quotes.)

## Files

/etc/urlview.conf

: system-wide urlview configuration file

~/.urlview
: urlview configuration file

## See Also

**[printf](https://linux.die.net/man/3/printf)** (3), **[regcomp](https://linux.die.net/man/3/regcomp)** (3), **[regex](https://linux.die.net/man/7/regex)** (7)

## Author

Michael Elkins <[me@cs.hmc.edu](mailto:me@cs.hmc.edu)>.

Modified for Debian by Luis Francisco Gonzalez <[luisgh@debian.org](mailto:luisgh@debian.org)>.

Modified for SuSE by Dr. Werner Fink <[werner@suse.de](mailto:werner@suse.de)> and Stepan Kasal <[kasal@suse.cz](mailto:kasal@suse.cz)>.

Changes put together by Thomas Roessler <[roessler@does-not-exist.org](mailto:roessler@does-not-exist.org)>.

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEI1xbgBJcO5DphSp0a1xJJw&pixel=true) ![https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/temu-avi/image-crop/845638fd-5cb3-4676-a118-450e5421f1b6.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/temu-avi/image-crop/845638fd-5cb3-4676-a118-450e5421f1b6.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRST74x7qZnLR5_JWk1SfUd4Pa5Qz2kJWB6mX6aD633HijvYFUuEmVmcEvIPQEDA3WZA23FKbA5Gek7ieO-f0GUIzwJVg)