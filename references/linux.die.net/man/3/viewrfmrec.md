---
title: viewrfmrec(3) - Linux man page
source: "https://linux.die.net/man/3/viewrfmrec"
---

# viewrfmrec(3) - Linux man page

## Name

viewrfmrec - displays rectangle caracteristics in RDS format.

## Synopsys

```
#include "rfmnnn.h"
 Void viewrfmrec( Rectangle )
    rdsrec_list ∗Rectangle;
```

## Parameter

*Rectangle*

RDS rectangle to visualizate.

## Description

The *viewrfmrec* function displays all rectangles which constitute a RDS object.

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
            rdsrec_list ∗Via;
            mbkenv();
            rdsenv();
            loadrdsparam();
            RdsFigure = addrdsfig ("core",sizeof ( UserStruct ) );
            MbkFigure->PHVIA = addphvia ( MbkFigure, CONT_VIA, 4, 7);
            Via = viambkrds(RdsFigure, MbkFigure->PHVIA);
            /∗ ∗/ viewrfmrec ( Via );
          }
```

## See Also

**librfm**