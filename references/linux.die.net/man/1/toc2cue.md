---
title: toc2cue(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/toc2cue"
---

# toc2cue(1) - Linux man page

## Name

toc2cue - converts a TOC files of ***[cdrdao](https://linux.die.net/man/1/cdrdao)** (1)* into a .cue file

## Synopsis

**toc2cue [** -v *verbosity_level* **]** *input_toc_file* output_cue_file

**toc2cue [** -V **]**

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEGZwc0nkwhP4lL2KllTZydM&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRnQjbpf-TodWkZNn8zcbNA3WSNDBSO9cQ-3inQqhAiarlrGMelYY0ZRaEkwCnZh6W2gD6v9bOaYYraCRpGcd_LFFP-iQ) **toc2cue** converts a TOC file of ***[cdrdao](https://linux.die.net/man/1/cdrdao)** (1)* into a .cue file.

Please note that the resulting cue file is only valid if the toc-file was created with ***[cdrdao](https://linux.die.net/man/1/cdrdao)** (1)* using the commands 'read-toc' or 'read-cd'. For manually created or edited toc-files the cue file may not be correct. This program just checks for the most obvious toc-file features that cannot be converted to a cue file. Furthermore, if the toc-file contains audio tracks the byte order of the image file will be wrong. This will result in static noise when the cue file is used for recording (even with ***[cdrdao](https://linux.die.net/man/1/cdrdao)** (1)* itself).

## Options

**-v** *verbosity_level*
: Sets the verbosity level to use, can be a integer between 1 and 3. By default, only fatal errors are displayed. A verbosity level of 1 shows warnings, 2 warnings and errors, 3 warnings, errors and internal errors.

**-V**
: Prints the version of toc2cue.

## See Also

***[cdrdao](https://linux.die.net/man/1/cdrdao)** (1)*

## Author

**toc2cue** was written by Andreas Mueller <[andreas@daneb.de](mailto:andreas@daneb.de)> and is part of ***[cdrdao](https://linux.die.net/man/1/cdrdao)** (1).*

This manual page was written by Francois Wendling <[frwendling@free.fr](mailto:frwendling@free.fr)> and revised by Daniel Baumann <[daniel@debian.org](mailto:daniel@debian.org)>, for the Debian project (but may be used by others).