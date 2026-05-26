---
title: mp4setvideoprofilelevel(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/mp4setvideoprofilelevel"
---

# mp4setvideoprofilelevel(3) - Linux man page

## Name

**MP4SetVideoProfileLevel** - Sets the minimum MPEG-4 video profile and level required to render the contents of the file

## Syntax

#include <mp4.h>

bool **MP4SetVideoProfileLevel** (  
MP4FileHandle *hFile* ,

u_int8_t *profileLevel*

)

## Arguments

*hFile*
: Specifies the mp4 file to which the operation applies.

## Return Values

Upon success, *true (1)* . Upon an error, false (0).

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEMs2PQfBaQHncKwOgasiBLg&pixel=true) ![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/thumbnail/s/c0d4c6286a90437e201a09a21207eaee_d970348955a7.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/thumbnail/s/c0d4c6286a90437e201a09a21207eaee_d970348955a7.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/algo_check/auto/99def3b6457b842f3e98773b733849cb_1748555345323.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/algo_check/auto/99def3b6457b842f3e98773b733849cb_1748555345323.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRx2X7-Zt2lgoQgs5RZvDIyJwkrdgIT5wO9aLxIOOdqG6CDxI-neiW53brbHBd1OJdj86el1aaZi1bbkFTZkkA0SrmDcA)

**MP4SetVideoProfileLevel** sets the minumum profile/level of MPEG-4 video support necessary to render the contents of the file.

ISO/IEC 14496-1:2001 MPEG-4 Systems defines the following values:  
0x00 Reserved

0x01 Simple Profile @ Level 3

0x02 Simple Profile @ Level 2

0x03 Simple Profile @ Level 1

0x04 Simple Scalable Profile @ Level 2

0x05 Simple Scalable Profile @ Level 1

0x06 Core Profile @ Level 2

0x07 Core Profile @ Level 1

0x08 Main Profile @ Level 4

0x09 Main Profile @ Level 3

0x0A Main Profile @ Level 2

0x0B N-Bit Profile @ Level 2

0x0C Hybrid Profile @ Level 2

0x0D Hybrid Profile @ Level 1

0x0E Basic Animated Texture @ Level 2

0x0F Basic Animated Texture @ Level 1

0x10 Scalable Texture @ Level 3

0x11 Scalable Texture @ Level 2

0x12 Scalable Texture @ Level 1

0x13 Simple Face Animation @ Level 2

0x14 Simple Face Animation @ Level 1

0x15-0x7F Reserved

0x80-0xFD User private

0xFE No audio profile specified

0xFF No audio required

## See Also

***[mp4](https://linux.die.net/man/3/mp4)** (3) **[mp4getvideoprofilelevel](https://linux.die.net/man/3/mp4getvideoprofilelevel)** (3)*