---
title: genlib_set_lores(3) - Linux man page
source: "https://linux.die.net/man/3/genlib_set_lores"
---

# genlib_set_lores(3) - Linux man page

## Name

GENLIB_SET_LORES - set the resistance value of a logical resistor, after its creation.

## Synopsys

```
#include "mlo.h"

void GENLIB_SET_LORES(figname,resname,newresi)
char ∗figname ;
char ∗resname ;
double newresi ;
```

## Parameters

*figname*

Name of the logical figure

*resname*

Instance name of the resistor

*newresi*

New resistance value

## Description

**GENLIB_SET_LORES** looks in the list of resistors of the logical model *figname* for a resistor identified by its instance *resname* and set the RESI field to the newresi value.

## Return Value

None

## Errors

**"∗∗∗ mbk error ∗∗∗ getlores impossible : resistor** *name* **doesn't exist in figure** *ptfig -> NAME* **"**

: No resistor matches the name.

## Example

```
#include <genlib.h>

int main(int argc,char ∗argv[])
{
  /∗ Create a figure to work on, a parallel resistor ∗/
  GENLIB_DEF_LOFIG("parallel_res") ;

 /∗ Define interface ∗/
  GENLIB_LOCON("i",IN,"input") ;
  GENLIB_LOCON("f",OUT,"output") ;

 /∗ Add resistors ∗/
  GENLIB_LORES(RESMIM,5.1,"input","output","res1") ;
  GENLIB_LORES(RESMIM,5.2,"input","output","res2") ;

 /* Modify resistors value */
  GENLIB_SET_LORES("parallel_res","res1",6.2) ;
  GENLIB_SET_LORES("parallel_res","res2",6.3) ;

 /∗ Save all that on disk ∗/
  GENLIB_SAVE_LOFIG() ;

 return 0 ;
}
```

## See Also

**mbk** (1), **[genlib_def_lofig](https://linux.die.net/man/3/genlib_def_lofig)** (3), ****[genlib_lores](https://linux.die.net/man/3/genlib_lores)** (3)**