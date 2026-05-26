---
title: genlib_set_locap(3) - Linux man page
source: "https://linux.die.net/man/3/genlib_set_locap"
---

# genlib_set_locap(3) - Linux man page

## Name

GENLIB_SET_LOCAP - set the capacitance value of a logical capacitor, after its creation.

## Synopsys

```
#include "mlo.h"

void GENLIB_SET_LOCAP(figname,capname,newcapa)
char ∗figname ;
char ∗capname ;
double newcapa ;
```

## Parameters

*figname*

Name of the logical figure

*capname*

Instance name of the capacitor

*newcapa*

New capacitance value

## Description

**GENLIB_SET_LOCAP** looks in the list of capacitors of the logical model *figname* for a capacitor identified by its instance *capname* and set the CAPA field to the newcapa value.

## Return Value

None

## Errors

**"∗∗∗ mbk error ∗∗∗ getlocap impossible : capacitor** *name* **doesn't exist in figure** *ptfig -> NAME* **"**

: No capacitor matches the name.

## Example

```
#include <genlib.h>

int main(int argc,char ∗argv[])
{
  /∗ Create a figure to work on, a parallel capacitor ∗/
  GENLIB_DEF_LOFIG("parallel_cap") ;

 /∗ Define interface ∗/
  GENLIB_LOCON("i",IN,"input") ;
  GENLIB_LOCON("f",OUT,"output") ;

 /∗ Add capacitors ∗/
  GENLIB_LOCAP(CAPMIM,5.1,"input","output","cap1") ;
  GENLIB_LOCAP(CAPMIM,5.2,"input","output","cap2") ;

 /* Modify capacitors value */
  GENLIB_SET_LOCAP("parallel_cap","cap1",6.2) ;
  GENLIB_SET_LOCAP("parallel_cap","cap2",6.3) ;

 /∗ Save all that on disk ∗/
  GENLIB_SAVE_LOFIG() ;

 return 0 ;
}
```

## See Also

**mbk** (1), **[genlib_def_lofig](https://linux.die.net/man/3/genlib_def_lofig)** (3), ****[genlib_locap](https://linux.die.net/man/3/genlib_locap)** (3)**