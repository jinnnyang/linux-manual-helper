---
title: explain_fclose_or_die(3) - Linux man pageTemu
source: "https://linux.die.net/man/3/explain_fclose_or_die"
---

# explain_fclose_or_die(3) - Linux man page

## Name

explain_fclose_or_die - close a stream and report errors

## Synopsis

#include <libexplain/fclose.h>  
void explain_fclose_or_die(FILE *fp);

## Description

The explain_fclose_or_die function is used to **[fflush](https://linux.die.net/man/3/fflush)** (3) and **[fclose](https://linux.die.net/man/3/fclose)** (3) the given stream. If there is an error, it will be reported using **[explain_fclose](https://linux.die.net/man/3/explain_fclose)** (3), and then terminates by calling exit(EXIT_FAILURE).

: 
  ```
  explain_fclose_or_die(fp);
  ```

*fp*

The fp, exactly as to be passed to the **[fclose](https://linux.die.net/man/3/fclose)** (3) system call.
Returns:
: Only returns on success. Reports error and process exits on failure.

## Copyright

libexplain version 0.52  
Copyright © 2008 Peter Miller

## Author

Written by Peter Miller <[pmiller@opensource.org.au](mailto:pmiller@opensource.org.au)>

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEIH0XwoA8RZIXRpaDdRa_lw&pixel=true) ![img](https://mktimg.kwcdn.com/material-image/69e2422b-391c-4b9c-a936-a799d7839702.png) ">![](https://aimg.kwcdn.com/upload_aimg/material_res/da88290c-664e-470c-be68-ae9ef78ec406.png.slim.png) ![img](https://img.kwcdn.com/product/fancy/f2215851-fa6e-469a-afe2-80f4d8f186b9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)