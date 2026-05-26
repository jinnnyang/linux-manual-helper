---
title: mp4addrtpimmediatedata(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/mp4addrtpimmediatedata"
---

# mp4addrtpimmediatedata(3) - Linux man page

## Name

**MP4AddRtpImmediateData** - Add immediate data to an RTP packet

## Syntax

#include <mp4.h>

bool **MP4AddRtpImmediateData** (  
MP4FileHandle *hFile* ,

MP4TrackId *hintTrackId* ,

u_int8_t* *pBytes* ,

u_int32_t *numBytes*

);

## Arguments

*hFile*
: Specifies the mp4 file to which the operation applies.

*hintTrackId*
: Specifies the hint track to which the operation applies.

*pBytes*
: Specifies a pointer to the immediate data that should be included in the current RTP packet.

*numBytes*
: Specifies the length in bytes of the immediate data that should be included in the current RTP packet.

## Return Values

Upon success, *true (1)* . Upon an error, false (0).

## Description

**MP4AddRtpImmediateData** adds immediate data to the current pending RTP packet. Typically, this is used to add RTP payload specific headers to RTP packets. Note that the size of a block of immediate data is limited to 14 bytes. But multiple immediate data blocks can be added if more space is needed.

## See Also

***[mp4](https://linux.die.net/man/3/mp4)** (3) MP4AddRtpPacket (3) MP4AddRtpImmediateData (3)*

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEDqgrUL_wv5gYegTkMUuMb8&pixel=true) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/352c5713-7567-4f62-970e-87351cbe499b.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/352c5713-7567-4f62-970e-87351cbe499b.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/8b937692-001e-4139-b44f-e6f54635e0d8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/8b937692-001e-4139-b44f-e6f54635e0d8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)