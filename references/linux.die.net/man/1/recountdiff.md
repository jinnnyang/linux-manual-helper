---
title: "recountdiff(1): recompute patch counts/offsets - Linux man pagetemu"
source: "https://linux.die.net/man/1/recountdiff"
---

# recountdiff(1) - Linux man page

## Name

recountdiff - recompute patch counts and offsets

## Synopsis

**recountdiff** [ *file* ...]

**recountdiff** {[--help] | [--version]}

## Description

**recountdiff** recomputes the counts and offsets in unified context diffs. It does this in two passes: first the counts are corrected by inspection of the actual patch lines, and then the offsets are adjusted according to the computed counts.

The corrected diff is sent to standard output.

## Options

**--help**

: Display a short usage message.

**--version**
: Display the version number of recountdiff.

## Limitations

There are some things that cannot be dealt with. If you have removed the first context line in a hunk, for example, there is no way for **recountdiff** to know that. For more precise fixing up, use **[rediff](https://linux.die.net/man/1/rediff)** (1), which uses the original and modified diffs.

## See Also

**[rediff](https://linux.die.net/man/1/rediff)** (1)

## Author

**Tim Waugh** <[twaugh@redhat.com](mailto:twaugh@redhat.com)>

: Package maintainer

## Referenced By

**[combinediff](https://linux.die.net/man/1/combinediff)** (1), **[interdiff](https://linux.die.net/man/1/interdiff)** (1) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEIYB5fUi-G9B6s4Tp7J2YwY&pixel=true) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/067979f5-acb1-4f75-af8a-48715d574e01.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/067979f5-acb1-4f75-af8a-48715d574e01.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRTzNKeEsMINvyTkHyfIeAsgg-1WYG7XiTKGybdONrkzpE-W_mw-71aMTHTMcVP7G1E7q-nJNhU6nQVm3rm9c-tGjLPVA)