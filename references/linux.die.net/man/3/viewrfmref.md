---
title: viewrfmref(3) - Linux man page
source: "https://linux.die.net/man/3/viewrfmref"
---

# viewrfmref(3) - Linux man page

## Name

viewrfmref - displays reference caracteristics in MBK and RDS format.

## Synopsys

```
#include "rfmnnn.h"
 void viewrfmref( Reference, Rectangle )
    phref_list  ∗Reference;
    rdsrec_list ∗Rectangle;
```

## Parameter

*reference*

MBK reference to visualizate.

*Rectangle*

RDS reference to visualizate.

## Description

The *viewrfmref* function displays caracteristics of a reference in MBK and RDS format.

## Return Value

nothing

## Errors

none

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
            rdsrec_list ∗RdsReference;
            mbkenv();
            rdsenv();
            loadrdsparam();
            RdsFigure = addrdsfig ("core",sizeof ( UserStruct ) );
            MbkFigure->PHREF = addphref ( MbkFigure, "ref_con", "rc_1", 2, 12);
            RdsReference = refmbkrds(RdsFigure, MbkFigure->PHREF);
            /∗ ∗/ viewrfmref ( MbkFigure->PHREF, RdsReference);
          }
```

## See Also

**librfm, refmbkrds, insrefmbkrds**