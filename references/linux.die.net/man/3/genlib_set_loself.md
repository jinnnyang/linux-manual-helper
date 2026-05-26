---
title: genlib_set_loself(3) - Linux man page
source: "https://linux.die.net/man/3/genlib_set_loself"
---

# genlib_set_loself(3) - Linux man page

## Name

GENLIB_SET_LOSELF - set the inductance value of a logical inductor, after its creation.

## Synopsys

```
#include "mlo.h"

void GENLIB_SET_LOSELF(figname,selfname,newself)
char ∗figname ;
char ∗selfname ;
double newself ;
```

## Parameters

*figname*

Name of the logical figure

*selfname*

Instance name of the inductor

*newself*

New inductance value

## Description

**GENLIB_SET_LOSELF** looks in the list of inductors of the logical model *figname* for a inductor identified by its instance *selfname* and set the SELF field to the newself value.

## Return Value

None

## Errors

**"∗∗∗ mbk error ∗∗∗ getloself impossible : inductor** *name* **doesn't exist in figure** *ptfig -> NAME* **"**

: No inductor matches the name.

## Example

```
#include <genlib.h>

int main(int argc,char ∗argv[])
{
  /∗ Create a figure to work on, a parallel inductor ∗/
  GENLIB_DEF_LOFIG("parallel_self") ;

 /∗ Define interface ∗/
  GENLIB_LOCON("i",IN,"input") ;
  GENLIB_LOCON("f",OUT,"output") ;

 /∗ Add inductors ∗/
  GENLIB_LOSELF(SELFMIM,5.1,"input","output","self1") ;
  GENLIB_LOSELF(SELFMIM,5.2,"input","output","self2") ;

 /* Modify inductors value */
  GENLIB_SET_LOSELF("parallel_self","self1",6.2) ;
  GENLIB_SET_LOSELF("parallel_self","self2",6.3) ;

 /∗ Save all that on disk ∗/
  GENLIB_SAVE_LOFIG() ;

 return 0 ;
}
```

## See Also

**mbk** (1), **[genlib_def_lofig](https://linux.die.net/man/3/genlib_def_lofig)** (3), ****[genlib_loself](https://linux.die.net/man/3/genlib_loself)** (3)**