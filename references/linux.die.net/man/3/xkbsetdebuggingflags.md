---
title: xkbsetdebuggingflags(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/xkbsetdebuggingflags"
---

# xkbsetdebuggingflags(3) - Linux man page

## Name

XkbSetDebuggingFlags - Change the values of any of the debug controls

## Synopsis

**Bool XkbSetDebuggingFlags (Display *** *display* **, unsigned int** *mask* **, unsigned int** *flags* **, char *** *msg* **, unsigned int** *ctrls_mask* **, unsigned int** *ctrls* **, unsigned int *** *ret_flags* **, unsigned int *** *ret_ctrls* **);**

## Arguments

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEI5QYu3fzCyu69RIfttzptA&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaR_mvCJ9tS7TtadXHn7YxGk0y_7YpDS_QzGnUIC4_Q4ndFwAWVhlhlPI9rRGnBQ0eEwkyty1Qti1RPghGwnQC0flR6kAA)

*- display*

: connection to X server

*- mask*

mask selecting debug output flags to change
*- flags*
: values for debug output flags selected by mask

*- msg*

message to print right now
*- ctrls_mask*
: mask selecting debug controls to change

*- ctrls*
: values for debug controls selected by ctrls_mask

*- ret_flags*
: resulting state of all debug output flags

*- ret_ctrls*
: resulting state of all debug controls

## Description

The debugging aids are intended for use primarily by Xkb implementors and are optional in any implementation.

There are two bitmasks that may be used to control debugging. One bitmask controls the output of debugging information, and the other controls behavior. Both bitmasks are initially all zeros.

To change the values of any of the debug controls, use *XkbSetDebuggingFlags.*

*XkbSetDebuggingFlags* modifies the debug output flags as specified by *mask* and flags, modifies the debug controls flags as specified by *ctrls_mask* and ctrls, prints the message *msg,* and backfills *ret_flags* and *ret_ctrls* with the resulting debug output and debug controls flags.

When bits are set in the debug output masks, *mask* and *flags,* Xkb prints debug information corresponding to each bit at appropriate points during its processing. The device to which the output is written is implementation-dependent, but is normally the same device to which X server error messages are directed; thus the bits that can be set in *mask* and *flags* is implementation-specific. To turn on a debug output selection, set the bit for the output in the *mask* parameter and set the corresponding bit in the *flags* parameter. To turn off event selection for an event, set the bit for the output in the *mask* parameter and do not set the corresponding bit in the *flags* parameter.

When bits are set in the debug controls masks, *ctrls_mask* and *ctrls,* Xkb modifies its behavior according to each controls bit. *ctrls_mask* and ctrls are related in the same way that *mask* and *flags* are. The valid controls bits are defined in Table 1.

*XkbSetDebuggingFlags* returns True if successful and False otherwise. The only protocol error it may generate is BadAlloc, if for some reason it is unable to allocate storage.

*XkbSetDebuggingFlags* is intended for developer use and may be disabled in production X servers. If it is disabled, *XkbSetDebuggingFlags* has no effect and does not generate any protocol errors.

The message in *msg* is written immediately. The device to which it is written is implementation dependent but is normally the same device where X server error messages are directed.

## Return Values

True

The *XkbSetDebuggingFlags* function returns True when successful.

False

The *XkbSetDebuggingFlags* function returns False when not successful.

## Diagnostics

**BadAlloc**

Unable to allocate storage