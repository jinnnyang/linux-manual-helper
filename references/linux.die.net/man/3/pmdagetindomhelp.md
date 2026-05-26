---
title: "pmdagetindomhelp(3): help text support for PMDA - Linux man page"
source: "https://linux.die.net/man/3/pmdagetindomhelp"
---

# pmdagetindomhelp(3) - Linux man page

## Name

**pmdaOpenHelp** , **pmdaGetHelp** , **pmdaGetInDomHelp** , **pmdaCloseHelp** , - help text support for a PMDA

## C Synopsis

**#include <pcp/pmapi.h>  
#include <pcp/impl.h>  
#include <pcp/pmda.h>**

**int pmdaOpenHelp(char *** *fname* **);  
char *pmdaGetHelp(int** *handle* **, pmID** *pmid* **, int** *type* **);  
char *pmdaGetInDomHelp(int** *handle* **, pmInDom** *indom* **, int** *type* **);  
void pmdaCloseHelp(int** *handle* **);**

**cc ... -lpcp_pmda -lpcp**

## Description

As part of the Performance Metrics Domain Agent (PMDA) API (see **[pmda](https://linux.die.net/man/3/pmda)** (3)), this group of routines is used to implement the processing of a PMDA's metric help information.

These routines are really intended for internal use, and should not need to be called directly from any PMDA code.

Briefly, the base name of the help text file (as created by **[newhelp](https://linux.die.net/man/1/newhelp)** (1)) is passed in via a **-h** command line option for a daemon PMDA or as an argument to **[pmdadaemon](https://linux.die.net/man/3/pmdadaemon)** (3) or **[pmdadso](https://linux.die.net/man/3/pmdadso)** (3). Then **pmdaOpenHelp** is called from **[pmdainit](https://linux.die.net/man/3/pmdainit)** (3) and returns a *handle* that is used in subsequent calls to identify a particular help text collection (each PMDA typically has only one such collection).

Requests for help text are passed to **[pmdatext](https://linux.die.net/man/3/pmdatext)** (3) which calls **pmdaGetHelp** or **pmdaGetInDomHelp** as required.

Other than error cases in **pmdaOpenHelp** , **pmdaCloseHelp** is not called.

## Diagnostics

**pmdaOpenHelp** returns a negative value for failure, suitable for decoding with **[pmerrstr](https://linux.die.net/man/3/pmerrstr)** (3). **pmdaGetHelp** and **pmdaGetInDomHelp** return NULL if the corresponding help text does not exist.

## Caveat

The PMDA must be using **PMDA_PROTOCOL_2** or later, as specified in the call to **[pmdadso](https://linux.die.net/man/3/pmdadso)** (3) or **[pmdadaemon](https://linux.die.net/man/3/pmdadaemon)** (3).

## See Also

**[newhelp](https://linux.die.net/man/1/newhelp)** (1), **[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmda](https://linux.die.net/man/3/pmda)** (3), **[pmdadaemon](https://linux.die.net/man/3/pmdadaemon)** (3), **[pmdadso](https://linux.die.net/man/3/pmdadso)** (3), **[pmdainit](https://linux.die.net/man/3/pmdainit)** (3), **[pmdatext](https://linux.die.net/man/3/pmdatext)** (3) and **[pmerrstr](https://linux.die.net/man/3/pmerrstr)** (3).