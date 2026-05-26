---
title: loadlofig(3) - Linux man page
source: "https://linux.die.net/man/3/loadlofig"
---

# loadlofig(3) - Linux man page

## Name

loadlofig - load a new logical cell model from disk

## Synopsys

```
#include "mlo.h"
void loadlofig(ptfig, figname, mode)
lofig_list ∗ptfig;
char ∗figname;
char mode;
```

## Parameters

*ptfig*

Pointer to an allocated but empty *lofig*

*figname*

Name of the figure to be loaded

*mode*

Loading mode

## Description

**loadlofig** fills the *lofig* pointed to by *ptfig* with the contents of a disk file called *figname* . The loading mode may be either **'A'** , then the entire content is parsed, or **'P'** then only connectors and extrernal signals are loaded in memory, or **'C'** , that loads the "complement" of an already partially loaded cell in order to keep the same pointer when accessing the same file.  
The **loadlofig** (3) function in fact performs a call to a parser, choosen by the **[mbk_in_lo](https://linux.die.net/man/1/mbk_in_lo)** (1) environment variable. The directories searched for the file are first the one sets by **[mbk_work_lib](https://linux.die.net/man/1/mbk_work_lib)** (1) and then, in the described order, the ones set by **[mbk_cata_lib](https://linux.die.net/man/1/mbk_cata_lib)** (1). See **[mbk_in_lo](https://linux.die.net/man/1/mbk_in_lo)** (1), **[mbk_work_lib](https://linux.die.net/man/1/mbk_work_lib)** (1), **[mbk_cata_lib](https://linux.die.net/man/1/mbk_cata_lib)** (1) and **[mbkenv](https://linux.die.net/man/3/mbkenv)** (3) for details.

## Errors

Some errors resulting from a call to **loadlofig** are due to the parsers, and are prefixed by the parser format (pf). **  
"∗∗∗ mbk error ∗∗∗ not supported logical input format 'xxx'"**

: The environment variable **MBK_IN_LO** is not set to a legal logical format.

**"∗∗∗ mbk error ∗∗∗ pfloadlofig : could not open file** *figname* **"**
: No file called *figname.ext* , where *ext* is the file format extension, has been found in the directories set by the environment.

**"∗∗∗ mbk error ∗∗∗ pfloadlofig : syntax error line x parsing** *figname.ext* **"**
: Either the file has been corrupted and its syntax is not legal, or there is a bug in the given parser.

## Example

```
#include "mlo.h"
lofig_list ∗get_the_lofig(figname, mode)
char ∗figname;
char mode;
{
lofig_list ∗pt;
```

**for (pt = HEAD_LOFIG; pt; pt = pt->NEXT) /∗ scan figure list ∗/**

**if (!strcmp(pt->NAME, figname))**

**break;**

**if (!pt) { /∗ figure doesn't exist ∗/**

**pt = addlofig(figname);**

**pt->MODE = mode == 'A' ? mode : 'P';**

**loadlofig(pt, figname, pt->MODE);**

**return pt;**

**}**

**if (ptfig->MODE != 'A') { /∗ figure exists interface only ∗/**

**if (mode == 'A') {**

**pt->MODE = 'A';**

**loadlofig(pt, figname, 'C');**

**return pt;**

**} else**

**return pt;**

**} else /∗ figure exists interface and body ∗/**

**return pt;**

**}**

## See Also

**mbk** (1), **[mbkenv](https://linux.die.net/man/3/mbkenv)** (3), **[lofig](https://linux.die.net/man/3/lofig)** (3), **[addlofig](https://linux.die.net/man/3/addlofig)** (3), **[getlofig](https://linux.die.net/man/3/getlofig)** (3), **[dellofig](https://linux.die.net/man/3/dellofig)** (3), **[savelofig](https://linux.die.net/man/3/savelofig)** (3), **[flattenlofig](https://linux.die.net/man/3/flattenlofig)** (3), **[rflattenlofig](https://linux.die.net/man/3/rflattenlofig)** (3), **[mbk_in_lo](https://linux.die.net/man/1/mbk_in_lo)** (1), **[mbk_work_lib](https://linux.die.net/man/1/mbk_work_lib)** (1), **[mbk_cata_lib](https://linux.die.net/man/1/mbk_cata_lib)** (1).

## Referenced By

**[lofigchain](https://linux.die.net/man/3/lofigchain)** (3), **[mbkfopen](https://linux.die.net/man/3/mbkfopen)** (3)