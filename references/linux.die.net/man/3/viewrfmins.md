---
title: viewrfmins(3) - Linux man page
source: "https://linux.die.net/man/3/viewrfmins"
---

# viewrfmins(3) - Linux man page

## Name

viewrfmins - displays instance caracteristics in MBK and RDS format.

## Synopsys

```
#include "rfmnnn.h"
 void viewrfmins( InstanceMbk, InstanceRds )
    phins_list  ∗InstanceMbk;
    rdsins_list ∗InstanceRds;
```

## Parameter

*InstanceMbk*

MBK instance to visualizate

*InstanceRds*

RDS instance to visualizate

## Description

The *viewrfmins* function displays caracteristics of an instance in MBK and RDS format.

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
            phins_list  ∗MbkInstance;
            rdsfig_list ∗RdsFigure;
            rdsins_list ∗RdsInstance;
            mbkenv();
            rdsenv();
            loadrdsparam();
            /∗ creates MbkFigure Named "core" ∗/
            MbkFigure        = addphfig("core");
            /∗ adds Mbk instance "n1_y" to MbkFigure named "core" ∗/
            MbkInstance      = addphins(MbkFigure,"n1_y","inv_1",NOSYM,4,9);
            /∗ creates RdsFigure named "core_2" ∗/
            RdsFigure        = addrdsfig("core_2",sizeof(UserStruct));
            /∗ creates RdsInstance with MbkInstance ∗/
            RdsInstance      = insmbkrds ( RdsFigure, MbkInstance, 'A', 0 );
            /∗ views Mbk and Rds Instance ∗/
            /∗ ∗/ viewrfmins ( MbkInstance, RdsInstance );
          }
```

## See Also

**librfm, insmbkrds**