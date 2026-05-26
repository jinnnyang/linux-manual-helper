---
title: "udunits(1): Unidata units utility - Linux man pagetemu"
source: "https://linux.die.net/man/1/udunits"
---

# udunits(1) - Linux man page

## Name

udunits - Unidata units utility

## Synopsis

**udunits [-d] [** *units-file* **]**

## Description

This utility uses the Unidata **[udunits](https://linux.die.net/man/3/udunits)** (3) library to display the transformation necessary to convert from one unit to another.

*units-file* contains unit definitions and is used to initialize the **[udunits](https://linux.die.net/man/3/udunits)** (3) library. If not specified, then the default units-file determined by the **[udunits](https://linux.die.net/man/3/udunits)** (3) library is used.

This utility works interactively and has two modes. In one mode, both an input and output unit specification are given, causing the utility to print the conversion between them:

```
You have: inch
 You want: cm
     <cm> = <inch>*2.54
     <cm> = <inch>/0.393701

You have: (15 lbs force/in)^2
 You want: atm2
     <atm2> = <(15 lbs force/in)^2>*0.995719
     <atm2> = <(15 lbs force/in)^2>/1.0043

You have: celsius
 You want: fahrenheit
     <fahrenheit> = <celsius>*1.8 + 32
     <fahrenheit> = <celsius>/0.555556 + 32
```

In the other mode, only an input unit specification is given. This causes the utility to print the definition -- in standard units -- of the input unit:

```
You have: fahrenheit
 You want:
     Definition: "0.555556 kelvin @ 255.372"

You have: geopotential meters
 You want:
     Definition: "9.80665 meter2 second-2"
```

See the manual page on the **[udunits](https://linux.die.net/man/3/udunits)** (3) library for a description of the unit-specification grammar.

## Options

**-d**

Have the **[yacc](https://linux.die.net/man/1/yacc)** (1)-generated parser print diagnostic messages. The default is no messages. This only works if the parser was compiled with the C preprocessor macro **YYDEBUG** defined.

## Diagnostics

This package prints (hopefully) self-explanatory error-messages.

## See Also

**[udunits](https://linux.die.net/man/3/udunits)** (3).

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEHM7d1hhSu6sF138eO10LZ4&pixel=true) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d1325853-6718-4d09-a2de-c0663987e7a8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d1325853-6718-4d09-a2de-c0663987e7a8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRlEaicvfRZnYQJH7O8lgLhBs1qrLkaGMP79Wzi09e0m7SpsdB9_qBHrDu4DJpfQR2Tw4I-IpRpAgWeu7ZWKPnbQWrvxQ)