---
title: transmission-edit(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/transmission-edit"
---

# transmission-edit(1) - Linux man page

## Name

**transmission-edit** - command-line utility to modify .torrent files' announce URLs

## Synopsis

**transmission-edit** [ **-h** ] [ **-a** *url* ] [ **-d** *url* ] [ **-r** *search replace* ] ***torrentfile** (s)*

: 
  ## Description

**transmission-edit** command-line utility to modify .torrent files' announce URLs

## Options

```
-h --help
```

: 
  Show a short help page and exit.
  
  **-a --add** *URL*  
  Add an announce URL to the torrent's announce-list if it's not already in the list
  
  **-d --delete** *URL*  
  Remove an announce URL from the torrent's announce-list
  
  **-r --replace** *search replace*  
  Substring search-and-replace inside a torrent's announce URLs. This can be used to change an announce URL when the tracker moves or your passcode changes.
  
  ## Examples

Update a tracker passcode in all your torrents:

```
$ transmission-edit -r old-passcode new-passcode ~/.config/transmission/torrents/*\.torrent
```

## Authors

Charles Kerr

## See Also

**[transmission-create](https://linux.die.net/man/1/transmission-create)** (1), **[transmission-daemon](https://linux.die.net/man/1/transmission-daemon)** (1), **transmission-edit** (1), **[transmission-gtk](https://linux.die.net/man/1/transmission-gtk)** (1), **[transmission-qt](https://linux.die.net/man/1/transmission-qt)** (1), **[transmission-remote](https://linux.die.net/man/1/transmission-remote)** (1), **[transmission-show](https://linux.die.net/man/1/transmission-show)** (1)

[http://www.transmissionbt.com/](http://www.transmissionbt.com/)

BSD June 9, 2010 BSD

## Referenced By

**[transmission-cli](https://linux.die.net/man/1/transmission-cli)** (1) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEFcMQUh04OzWtHM6CA_cXp4&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQwX_UTMst6S7tjsvC5fpZRDkXYc8x0pdS5uCrV9Oa-vrl6miiHECl6I9O3bjND_19IWTxA02FyU-2Y6BUFO-NDU-XNZA)