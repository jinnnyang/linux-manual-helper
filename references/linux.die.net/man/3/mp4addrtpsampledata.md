---
title: mp4addrtpsampledata(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/mp4addrtpsampledata"
---

# mp4addrtpsampledata(3) - Linux man page

## Name

**MP4AddRtpSampleData** - Add media sample data to an RTP packet

## Syntax

#include <mp4.h>

bool **MP4AddRtpSampleData** (  
MP4FileHandle *hFile* ,

MP4TrackId *hintTrackId* ,

MP4SampleId *sampleId* ,

u_int32_t *dataOffset* ,

u_int32_t *dataLength*

);

## Arguments

*hFile*
: Specifies the mp4 file to which the operation applies.

*hintTrackId*
: Specifies the hint track to which the operation applies.

*sampleId*
: Specifies the reference media sample id from which the media data should be taken.

*dataOffset*
: Specifies the byte offset in the specified media sample where data should be taken from for the current RTP packet.

*dataLength*
: Specifies the length in bytes of the media data that should be included in the current RTP packet.

## Return Values

Upon success, *true (1)* . Upon an error, false (0).

## Description

**MP4AddRtpSampleData** adds a reference in the current pending RTP packet to the media data in the specified media sample of the reference media track. Note this is a reference, not a copy, of the media data.

## See Also

***[mp4](https://linux.die.net/man/3/mp4)** (3) MP4AddRtpPacket (3) MP4AddRtpImmediateData (3)*

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEJous-FkCYFNoj259u2DYqM&pixel=true) ![https://img.kwcdn.com/product/fancy/03d7f919-d20e-426d-991a-2b4a834e2d24.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/03d7f919-d20e-426d-991a-2b4a834e2d24.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)