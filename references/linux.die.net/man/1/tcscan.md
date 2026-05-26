---
title: tcscan(1) - Linux man pagetemutemu
source: "https://linux.die.net/man/1/tcscan"
---

# tcscan(1) - Linux man page

## Name

tcscan - scan multimedia streams from medium and print information on the standard output

## Synopsis

**tcscan**
: **-i** *name* [ **-x** *codec* ] [ **-e** *r[,b[,c]]* ] [ **-b** *bitrate* ] [ **-w** *num* ] [ **-f** *rate* ] [ **-d** *verbosity* ] [ **-v** ]

## Copyright

**tcscan** is Copyright © by Thomas Oestreich.

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEP7iGGl4DVTm-oVD9oK6EEA&pixel=true) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTpKyoT1qGMLwvubCCT1ncomdJM07MMLoKFWNcNNcLQwwjg_yv5HBUJKs2_zolcNItMfjnvSKsVCm9rV_pvt09nbS274Q) **tcscan** is part of and usually called by **transcode** .  
However, it can also be used independently.  
**tcscan** reads source (from stdin if not explicitely defined) and prints on the standard output.

## Options

**-i *name***
: Specify input source. If ommited, *stdin* is assumed.  
  You can specify a file, directory, device, mountpoint or host address as input source. **tcscan** usually handles the different types correctly.

**-d** *level*
: 
  With this option you can specify a bitmask to enable different levels of verbosity (if supported). You can combine several levels by adding the corresponding values:
  
  QUIET 0
  
  INFO 1
  
  DEBUG 2
  
  STATS 4
  
  WATCH 8
  
  FLIST 16
  
  VIDCORE 32
  
  SYNC 64
  
  COUNTER 128
  
  PRIVATE 256

**-v**
: Print version information and exit.

## Notes

**tcscan** is a front end for scaning various source types and is used in **transcode** 's import modules. **tcscan** does a complete scan of the source to gather information.

## Examples

The command **tcscan -i foo.avi** prints header information about the AVI-file itself and lists details on the video and audio content, e.g., keyframes, chunk structure.

The command **cat audio.pcm | tcscan -x pcm -e 48000,16,2** simply determines the playtime lenghth of the raw audio stream.

The command **tcscan -x mp3 -i input.mp3** will print the number of chunks in the MP3 file and the average bitrate.

## Authors

**tcscan** was written by Thomas Oestreich  
<[ostreich@theorie.physik.uni-goettingen.de](mailto:ostreich@theorie.physik.uni-goettingen.de)> with contributions from many others. See AUTHORS for details.

## See Also

***[avifix](https://linux.die.net/man/1/avifix)** (1)* , ***[avisync](https://linux.die.net/man/1/avisync)** (1)* , ***[avimerge](https://linux.die.net/man/1/avimerge)** (1)* , ***[avisplit](https://linux.die.net/man/1/avisplit)** (1)* , ***[tcprobe](https://linux.die.net/man/1/tcprobe)** (1)* , ***tcscan** (1)* , ***[tccat](https://linux.die.net/man/1/tccat)** (1)* , ***[tcdemux](https://linux.die.net/man/1/tcdemux)** (1)* , ***[tcextract](https://linux.die.net/man/1/tcextract)** (1)* , ***[tcdecode](https://linux.die.net/man/1/tcdecode)** (1)* , ***[transcode](https://linux.die.net/man/1/transcode)** (1)*

## Referenced By

**[aviindex](https://linux.die.net/man/1/aviindex)** (1), **[tcmodinfo](https://linux.die.net/man/1/tcmodinfo)** (1) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEP7iGGl4DVTm-oVD9oK6EEA&pixel=true) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)