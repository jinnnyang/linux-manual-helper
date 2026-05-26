---
title: "torify(1): wrapper for torsocks/tsocks/tor - Linux man pagetemu"
source: "https://linux.die.net/man/1/torify"
---

# torify(1) - Linux man page

## Name

torify - wrapper for torsocks or tsocks and tor

## Synopsis

**torify** *application* [ *application's arguments* ]

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEKwJkFhuL7IUfq7bYQR-Wjo&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRZUClc56kx8N-4vZlONan6fN6ATc3A1M4qzWkH3R9y4fi5cSzDQzgZSg8Lms-gsjHYLh-ULkhd_rknh0d72h-oqm7uQg)

**torify** is a simple wrapper that attempts to find the best underlying Tor wrapper available on a system. It calls torsocks or tsocks with a tor specific configuration file.

torsocks is an improved wrapper that explicitly rejects UDP, safely resolves DNS lookups and properly socksifies your TCP connections.

tsocks itself is a wrapper between the tsocks library and the application that you would like to run socksified.

Please note that since both method use LD_PRELOAD, torify cannot be applied to suid binaries.

## Warning

You should also be aware that the way tsocks currently works only TCP connections are socksified. Be aware that this will in most circumstances not include hostname lookups which would still be routed through your normal system resolver to your usual resolving nameservers. The **[tor-resolve](https://linux.die.net/man/1/tor-resolve)** (1) tool can be useful as a workaround in some cases. The Tor FAQ at [https://wiki.torproject.org/noreply/TheOnionRouter/TorFAQ](https://wiki.torproject.org/noreply/TheOnionRouter/TorFAQ) might have further information on this subject.

When used with torsocks, torify should not leak DNS requests or UDP data.

Both will leak ICMP data.

## See Also

**[tor](https://linux.die.net/man/1/tor)** (1), **[tor-resolve](https://linux.die.net/man/1/tor-resolve)** (1), **[torsocks](https://linux.die.net/man/1/torsocks)** (1), **[tsocks](https://linux.die.net/man/1/tsocks)** (1), **[tsocks.conf](https://linux.die.net/man/5/tsocks.conf)** (5).

## Author

**Peter Palfrader**

: Author.

## Referenced By

**[usewithtor](https://linux.die.net/man/1/usewithtor)** (1)