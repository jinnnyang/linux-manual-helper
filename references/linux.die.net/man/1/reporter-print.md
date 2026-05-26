---
title: reporter-print(1) - Linux man pageTemu
source: "https://linux.die.net/man/1/reporter-print"
---

# reporter-print(1) - Linux man page

## Name

reporter-print - Prints problem information to standard output or FILE.

## Synopsis

*reporter-print* [-v] [-d DIR] [-o FILE] [-a yes/no] [-r]

## Description

The tool reads problem directory DIR and prints its text representation to stdout or to a specified FILE.

**Integration with ABRT events**

*reporter-print* can be used as a reporter, to allow users to report problems by writing them to a file. Example:
: 
  ```
  EVENT=report  reporter-print -o "${Log_File:-/tmp/abrt.log}"
  ```

## Options

-d DIR

: Path to problem directory.

-v
: Be more verbose. Can be given multiple times.

-o FILE
: Output file

-a yes/no
: If -o FILE is specified, controls whether FILE is appended to, or overwritten. (default: no)

-r
: Add a record to *reported_to* in DIR which specifies that this problem was reported. Some tools use this to differentiate between problems which were and weren't yet reported.

**Output format**

The output is designed to be machine-parsable. The elements which have only one line are printed in the form
: 
  ```
  NAME:<whitespace>VALUE
  ```

Elements which have more than one line are printed in the form
: 
  ```
  NAME:
  :LINE1
  :LINE2
  :LINE3
  ```

Output may contain empty lines for better readability.

## Authors

• ABRT team

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEID7NCVcTBflohsf5whfFp8&pixel=true) ![img](https://mktimg.kwcdn.com/material-image/69e2422b-391c-4b9c-a936-a799d7839702.png) ">![](https://aimg.kwcdn.com/upload_aimg/material_res/da88290c-664e-470c-be68-ae9ef78ec406.png.slim.png) ![img](https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/fancy/ca66420c-10ac-4a1b-9817-b621a9af084b.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/fancy/f53d5567-0223-4e99-a421-69b15946d242.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRSzbhL3ZqGcxloVH9n0tewHPo2IyvmTBgVLxKGuQJx5sLorrz3zF6_vCDLiLut8XPNASNcowWX6Q0IYtvKz4FAXvnc9g)