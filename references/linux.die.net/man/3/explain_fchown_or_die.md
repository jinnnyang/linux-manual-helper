---
title: explain_fchown_or_die(3) - Linux man pageTemu
source: "https://linux.die.net/man/3/explain_fchown_or_die"
---

# explain_fchown_or_die(3) - Linux man page

## Name

explain_fchown_or_die - change ownership of a file and report errors

## Synopsis

#include <libexplain/fchown.h>  
void explain_fchown_or_die(int fildes, int owner, int group);

## Description

The **explain_fchown_or_die** function is used to call the **[fchown](https://linux.die.net/man/2/fchown)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from **[explain_fchown](https://linux.die.net/man/3/explain_fchown)** (3), and then the process terminates by calling exit(EXIT_FAILURE).

This function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_fchown_or_die(fildes, owner, group);
  ```

*fildes*

The fildes, exactly as to be passed to the **[fchown](https://linux.die.net/man/2/fchown)** (2) system call.

*owner*

The owner, exactly as to be passed to the **[fchown](https://linux.die.net/man/2/fchown)** (2) system call.

*group*

The group, exactly as to be passed to the **[fchown](https://linux.die.net/man/2/fchown)** (2) system call.
Returns:
: This function only returns on success. On failure, prints an explanation and exits.

## See Also

**[fchown](https://linux.die.net/man/2/fchown)** (2)

: change ownership of a file

**[explain_fchown](https://linux.die.net/man/3/explain_fchown)** (3)
: explain **[fchown](https://linux.die.net/man/2/fchown)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2008 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEIH0XwoA8RZIXRpaDdRa_lw&pixel=true) ![img](https://mktimg.kwcdn.com/material-image/69e2422b-391c-4b9c-a936-a799d7839702.png) ">![](https://aimg.kwcdn.com/upload_aimg/material_res/da88290c-664e-470c-be68-ae9ef78ec406.png.slim.png) ![img](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRGRTlE6JC0Fp16sasqTJRQTqbNzEOzYPVO2OFmmBGvdZnmlkYhQ-uqIgOtlwVsmBJOsBI3b_-26lhkHRosIexwoo848g)