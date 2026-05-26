---
title: strmatch(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/strmatch"
---

# strmatch(3) - Linux man page

## Name

Tcl_StringMatch, Tcl_StringCaseMatch - test whether a string matches a pattern

## Synopsis

```
#include <tcl.h>

 int
 Tcl_StringMatch ( string ,  pattern )

int
 Tcl_StringCaseMatch ( string ,  pattern ,  nocase )
```

## Arguments

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEMs2PQfBaQHncKwOgasiBLg&pixel=true) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSvsiIKZZyXBrqTi6F8qoide_gmm5JqAbm-hBgIxfS5FZ-k4DVA2HnqrNXWLbsWMpc5KzyMu8O3Ahoizrl2p5e9yUKXUQ)

char **string* (in)

String to test.

char **pattern* (in)

Pattern to match against string. May contain special characters from the set *?\[].

int *nocase* (in)

Specifies whether the match should be done case-sensitive (0) or case-insensitive (1).

_________________________________________________________________

## Description

This utility procedure determines whether a string matches a given pattern. If it does, then **Tcl_StringMatch** returns 1. Otherwise **Tcl_StringMatch** returns 0. The algorithm used for matching is the same algorithm used in the ''string match'' Tcl command and is similar to the algorithm used by the C-shell for file name matching; see the Tcl manual entry for details. │

In **Tcl_StringCaseMatch** , the algorithm is the same, but you have the │ option to make the matching case-insensitive. If you choose this (by │ passing **nocase** as 1), then the string and pattern are essentially │ matched in the lower case.

## Keywords

match, pattern, string

## Referenced By

**[objcmdwrite](https://linux.die.net/man/3/objcmdwrite)** (3), **[tclcommandwriting](https://linux.die.net/man/3/tclcommandwriting)** (3)