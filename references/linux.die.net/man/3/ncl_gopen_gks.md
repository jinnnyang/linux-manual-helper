---
title: "ncl_gopen_gks(3): opens GKS package - Linux man pagetemu"
source: "https://linux.die.net/man/3/ncl_gopen_gks"
---

# ncl_gopen_gks(3) - Linux man page

## Name

gopen_gks (Open GKS) - opens the GKS package

## Synopsis

#include <ncarg/gks.h>

void gopen_gks(const char *err_file, size_t mem_unit);

## Description

err_file
: (Input) - The place to which error messages are to be written. Typically this should be "stdout".

mem_unit
: (Input) - The dimension of an internal buffer. Currently in NCAR GKS-0A, mem_unit is ignored.

## Usage

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEGelFW6JasYKKU4zOm40vB4&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) To get output to any workstation, gopen_gks, gopen_ws and gactivate_ws must be called in that order. For jobs producing only CGM output, the three calls to gopen_gks, gopen_ws, and gactivate_ws can be replaced with a call to the SPPS function c_opngks().

## Access

To use the GKS C-binding routines, load the ncarg_gks and ncarg_c libraries.

## See Also

Online: *****gopen_ws** (3NCARG)*** **,** *****gactivate_ws** (3NCARG)*** **,** *****gdeactivate_ws** (3NCARG)*** **,** *****gclose_ws** (3NCARG)*** **,** *****gclose_gks** (3NCARG)*** **,** *****gupd_ws** (3NCARG)*** **,** *****opngks** (3NCARG)*** **,** *****clsgks** (3NCARG)*** **,** *****gks** (3NCARG)*** **,** *****ncarg_gks_cbind** (3NCARG)***

Hardcopy: User's Guide for NCAR GKS-0A Graphics; NCAR Graphics Fundamentals, UNIX Version

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.