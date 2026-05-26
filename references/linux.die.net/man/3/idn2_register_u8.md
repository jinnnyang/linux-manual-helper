---
title: "idn2_register_u8(3): API function - Linux man pagetemu"
source: "https://linux.die.net/man/3/idn2_register_u8"
---

# idn2_register_u8(3) - Linux man page

## Name

idn2_register_u8 - API function

## Synopsis

**#include <idn2.h>**

**int idn2_register_u8(const uint8_t *** *ulabel* **, const uint8_t *** *alabel* **, uint8_t **** *insertname* **, int** *flags* **);**

## Arguments

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEErlvCX-zwicblI2aDIRljM&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)

const uint8_t * ulabel
: input zero-terminated UTF-8 and Unicode NFC string, or NULL.

const uint8_t * alabel
: input zero-terminated ACE encoded string (xn--), or NULL.

uint8_t ** insertname
: newly allocated output variable with name to register in DNS.

int flags
: optional **idn2_flags** to modify behaviour.

## Description

Perform IDNA2008 register string conversion on domain label *ulabel* and *alabel* , as described in section 4 of RFC 5891. Note that the input *ulabel* must be encoded in UTF-8 and be in Unicode NFC form.

Pass **IDN2_NFC_INPUT** in *flags* to convert input *ulabel* to NFC form before further processing.

It is recommended to supply both *ulabel* and *alabel* for better error checking, but supplying just one of them will work. Passing in only *alabel* is better than only *ulabel* . See RFC 5891 section 4 for more information.

## Returns

On successful conversion **IDN2_OK** is returned, when the given *ulabel* and *alabel* does not match each other **IDN2_UALABEL_MISMATCH** is returned, when either of the input labels are too long **IDN2_TOO_BIG_LABEL** is returned, when *alabel* does does not appear to be a proper A-label **IDN2_INVALID_ALABEL** is returned, or another error code is returned.

## See Also

The full documentation for **libidn2** is maintained as a Texinfo manual. If the **info** and **libidn2** programs are properly installed at your site, the command

**info libidn2**

should give you access to the complete manual.