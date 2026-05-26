---
title: viewrfmvia(3) - Linux man page
source: "https://linux.die.net/man/3/viewrfmvia"
---

# viewrfmvia(3) - Linux man page

## Name

viewrfmvia - displays contact caracteristics in MBK and RDS format.

## Synopsys

```
#include "rfmnnn.h"
void viewrfmvia( Via, Rectangle )
   phvia_list  ∗Via;
   rdsrec_list ∗Rectangle;
```

## Parameter

*Via*

MBK contact to visualizate.

*Rectangle*

RDS contact Rds to visualizate.

## Description

The *viewrfmvia* function displays caracteristics of a contact in MBK and RDS format.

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
            rdsrec_list ∗RdsVia;
            mbkenv();
            rdsenv();
            loadrdsparam();
            RdsFigure = addrdsfig ("core",sizeof ( UserStruct ) );
            MbkFigure->PHVIA = addphvia ( MbkFigure, CONT_VIA, 3, 7);
            RdsVia = viambkrds(RdsFigure, MbkFigure->PHVIA);
            /∗ ∗/ viewrfmvia ( MbkFigure->PHVIA, RdsVia );
          }
```

## See Also

**librfm, viambkrds, insviambkrds**