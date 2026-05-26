---
title: y4mtoppm(1) - Linux man pagetemutemu
source: "https://linux.die.net/man/1/y4mtoppm"
---

# y4mtoppm(1) - Linux man page

## Name

y4mtoppm - Convert YUV4MPEG2 stream to PPM images

## Synopsis

**y4mtoppm** [ *options* ]

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEGXyMiWqvRPtpP5k3AGRR_k&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRSusAgQ-MaoWUEVsDIj1OeE4fX-30sGNME1s17VlXxjRhAO0mYc73FZRGdMz2EmrwWGHCtOgmX83njLa0c6Lg0tUOnWg)

**y4mtoppm** converts a YUV4MPEG2 stream into a sequence of raw PPM images.

Output is to stdout (but feel free to have the shell redirect to a file).

Input is read from stdin, like all other YUV4MPEG2 filters and tools. YUV4MPEG2 streams contain frames using the Y'CbCr colorspace (ITU-R BT.601). **y4mtoppm** will convert each pixel to the usual R'G'B' colorspace used for computer graphics.

YUV4MPEG2 streams may (often!) have subsampled chroma planes. **y4mtoppm** can upsample "4:2:0 JPEG" streams using a simple, lousy algorithm. Better results will be obtained using a filters such as **y4mscaler** (1) which are capable of general-purpose subsampling operations. **y4mtoppm** will fail on streams which have chroma subsampling modes other than 4:4:4 or 4:2:0-JPEG.

For interlaced streams, these operations are performed on each field individually. Fields can be output as separate PPM images in time-order (default), or interleaved into full-frame images.

If multiple PPM images are generated, they are simply output one after another. If you want to turn such a "multi-image" PPM stream/file into individual files, use **pnmsplit** . (Some PNM filters can process multi-image files/streams; however, many written before June 2000 will only process the first image.)

**y4mtoppm** and **ppmtoy4m** are inverses of each other; you can pipe the output of one into the other, and vice-versa. Note that the colorspace (and subsampling) operations are lossy in both directions. And, when converting to PPM, information on interlacing and sample aspect ratio is lost (but can be reconstructed by supplying command-line arguments to **ppmtoy4m** ).

## Options

**y4mtoppm** accepts the following options:

**-L**

For interlaced streams, output a single PPM image for each frame, containing two interleaved fields. (Otherwise, two PPM images will be generated for each frame; one per field.)
**-v** *[0,1,2]*
: Set verbosity level. 0 = warnings and errors only. 1 = add informative messages, too. 2 = add chatty debugging message, too.

## Examples

To turn the first 15 frames of an (MJPEG or DV) AVI file into individual PPM files:

: lav2yuv -f 15 your-video.avi | y4mtoppm | pnmsplit - "your-video-%d.ppm"

## Author

This man page was written by Matt Marjanovic.  
If you have questions, remarks, problems or you just want to contact the developers, the main mailing list for the MJPEG-tools is: *[mjpeg-users@lists.sourceforge.net](mailto:mjpeg-users@lists.sourceforge.net)*

For more info, see our website at
: [http://mjpeg.sourceforge.net/](http://mjpeg.sourceforge.net/)

## See Also

**[ppm](https://linux.die.net/man/5/ppm)** (5), **[pnm](https://linux.die.net/man/5/pnm)** (5), **[ppmtoy4m](https://linux.die.net/man/1/ppmtoy4m)** (1), **[mjpegtools](https://linux.die.net/man/1/mjpegtools)** (1), **[mpeg2enc](https://linux.die.net/man/1/mpeg2enc)** (1), **[lav2yuv](https://linux.die.net/man/1/lav2yuv)** (1), **[pnmsplit](https://linux.die.net/man/1/pnmsplit)** (1), **y4mscaler** (1)

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEBYmSX-dW9g23sznti9xNJw&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRbsWvHY46Hlqexu1W5KbB-zX7uz3XYq3Qzrra0XoQ5AvFpm8sCwjVE83z5F0D1ByETzb-v2iRKiROX9nO2yzDFukf3ug)