---
title: "pmdadesc(3): description of metric from PMDA - Linux man pagetemu"
source: "https://linux.die.net/man/3/pmdadesc"
---

# pmdadesc(3) - Linux man page

## Name

**pmdaDesc** - get the description of a metric from a PMDA

## C Synopsis

**#include <pcp/pmapi.h>  
#include <pcp/impl.h>  
#include <pcp/pmda.h>**

**int pmdaDesc(pmID** *pmid* **, pmDesc *** *desc* **, pmdaExt *** *pmda* **);**

**cc ... -lpcp_pmda -lpcp**

## Description

**pmdaDesc** uses the standard **[pmda](https://linux.die.net/man/3/pmda)** (3) data structures to return the **pmDesc** description in *desc* for the metric identified by *pmid* .

## Diagnostics

If the *pmid* does not correspond to any metric supported by this PMDA, **pmdaDesc** returns **PM_ERR_PMID** .

## Caveat

The PMDA must be using **PMDA_INTERFACE_2** or later, as specified in the call to **[pmdadso](https://linux.die.net/man/3/pmdadso)** (3) or **[pmdadaemon](https://linux.die.net/man/3/pmdadaemon)** (3).

## See Also

**[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmda](https://linux.die.net/man/3/pmda)** (3), **[pmdadaemon](https://linux.die.net/man/3/pmdadaemon)** (3), **[pmdadso](https://linux.die.net/man/3/pmdadso)** (3) and **[pmlookupdesc](https://linux.die.net/man/3/pmlookupdesc)** (3).

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEARuR61QI3ia5QnUkWFUOmc&pixel=true) ![https://img.kwcdn.com/product/fancy/8b937692-001e-4139-b44f-e6f54635e0d8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/8b937692-001e-4139-b44f-e6f54635e0d8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/f53d5567-0223-4e99-a421-69b15946d242.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/f53d5567-0223-4e99-a421-69b15946d242.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fmket/a02ec990541b0560a05116ec9c9727a7.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fmket/a02ec990541b0560a05116ec9c9727a7.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/5b611383-91b5-4e74-9b07-ca715b02fbf7.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/5b611383-91b5-4e74-9b07-ca715b02fbf7.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)