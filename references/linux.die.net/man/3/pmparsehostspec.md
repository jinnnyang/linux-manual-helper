---
title: pmparsehostspec(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/pmparsehostspec"
---

# pmparsehostspec(3) - Linux man page

## Name

**__pmParseHostSpec** , **__pmFreeHostSpec** - uniform host specification parser

## C Synopsis

**#include <pcp/pmapi.h>**

**int __pmParseHostSpec(const char *** *string* **, pmHostSpec **** *rsltp* **, int *** *count* **, char **** *errmsg* **);**
**void __pmFreeHostSpec(pmHostSpec *** *rslt* **, int** *count* **);**

**cc ... -lpcp**

## Description

**__pmParseHostSpec** accepts a **string** specifying the location of a PCP performance metric collector daemon. The syntax of the various formats of this **string** is described in **[pcpintro](https://linux.die.net/man/1/pcpintro)** (1) where several examples are also presented.

The syntax allows the initial **[pmcd](https://linux.die.net/man/1/pmcd)** (1) hostname to be optionally followed by a list of port numbers, which will be tried in order when connecting to **pmcd** on that host. The portlist is separated from the hostname using a colon, and each port in the list is comma-separated.

In addition, one or more optional **[pmproxy](https://linux.die.net/man/1/pmproxy)** (1) hosts can be specified (currently, only one proxy host is supported by the PCP protocols). These are separated from each other and from the **pmcd** component using the @ character. These may also be followed by an optional port list, using the same comma-separated syntax as before.

**__pmParseHostSpec** takes a null-terminated host specification **string** and returns an array of **pmHostSpec** structures, where the array has **count** entries.

These **pmHostSpec** structures that are returned via **rsltp** represent each individual host in the specification **string** and has the following declaration:

```
typedef struct {
    char    *name;       /* hostname (always valid) */
    int     *ports;      /* array of host port numbers */
    int     nports;      /* number of ports in host port array */
} pmHostSpec;
```

**__pmParseHostSpec** returns 0 if the given **string** was successfully parsed. In this case all the storage allocated by **__pmParseHostSpec** can be released by calling **__pmFreeHostSpec** using the address returned from **__pmParseHostSpec** via **rsltp** .

**__pmParseHostSpec** returns **PM_ERR_GENERIC** and a dynamically allocated error message string in **errmsg** , if the given **string** does not parse, and the user-supplied **errmsg** pointer is non-null. Be sure to **free** (3C) the error message string in this situation.

In the case of an error, **rsltp** is undefined. In the case of success, **errmsg** is undefined.

## See Also

**[pmcd](https://linux.die.net/man/1/pmcd)** (1), **[pmproxy](https://linux.die.net/man/1/pmproxy)** (1), **[pmchart](https://linux.die.net/man/1/pmchart)** (1), **[pmapi](https://linux.die.net/man/3/pmapi)** (3) and **[pmnewcontext](https://linux.die.net/man/3/pmnewcontext)** (3).

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEEldHZ35pwTp3qOymz_9oRo&pixel=true) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/067979f5-acb1-4f75-af8a-48715d574e01.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/067979f5-acb1-4f75-af8a-48715d574e01.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRiKKKS-S00SmQ9hNgpOyk_OeNAUB-bn8sGFqkO1e2eiaii6e23sDuNMV-DPDvy3sNNYhgG--quVwF8G2u4QT7Uudi5lQ)