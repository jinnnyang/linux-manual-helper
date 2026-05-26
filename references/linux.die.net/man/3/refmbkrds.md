---
title: refmbkrds(3) - Linux man page
source: "https://linux.die.net/man/3/refmbkrds"
---

# refmbkrds(3) - Linux man page

## Name

refmbkrds - adds to RDS figure a references from a MBK figure

## Synopsys

```
#include "rfmnnn.h"
 rdsrec_list ∗refmbkrds( Figure, Reference )
   rdsfig_list ∗Figure;
   phref_list  ∗Reference;
```

## Parameter

*Figure*

The RDS figure which has to receive the reference to convert.

*Reference*

MBK reference to convert to RDS rectangle.

## Description

The *refmbkrds* function creates a RDS reference with a MBK reference. The reference is attached to the RDS figure in parameter of the refmbkrds function.

## Return Value

Pointer to the newly created RDS reference.

## Errors

**"Rds202: rdsalloc error, can't continue !"**

: it's impossible to allocate the memory size desired

## Example

```
#include "mphnnn.h"
        #include "mutnnn.h"
        #include "rdsnnn.h"
        #include "rfmnnn.h"
        #include "rtlnnn.h"
        typedef struct UserStruct
         {
           char ∗STRING;
           void ∗USER1;
         } UserStruct;
        main()
          {
            phfig_list  ∗MbkFigure;
            rdsfig_list ∗RdsFigure;
            rdsrec_list ∗Ref;
            mbkenv();
            rdsenv();
            loadrdsparam();
            RdsFigure = addrdsfig ("core",sizeof ( UserStruct ) );
            MbkFigure->PHREF = addphref ( MbkFigure,"ref_con", "ref_1", 9, 15);
            Ref = refmbkrds (RdsFigure, MbkFigure->PHREF);
            viewrdsrec ( Ref );
          }
```

## See Also

**librfm, viewrfmref, loadrdsparam**