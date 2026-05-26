---
title: genlib_loself(3) - Linux man page
source: "https://linux.die.net/man/3/genlib_loself"
---

# genlib_loself(3) - Linux man page

## Name

GENLIB_LOSELF - add a logical inductor to the current netlist figure

## Synopsys

```
#include <genlib.h>

void GENLIB_LOSELF(type,self,scon1,scon1,name)
char type ;
double self ;
char ∗scon1, ∗scon1 ;
char ∗name ;
```

## Parameters

*type*

Type of the inductor to be created in the current figure

*self*

Inductance value.

*scon1, scon1*

Name of the signals on which the given inductor connectors are to be linked.

*name*

Inductor name. The unicity of the name is not checked.

## Description

**LOSELF** adds a logical inductor to the current working figure. This inductor has each of its pin logicaly linked to the adequat signal given as parameter. For the time being, the *type* attribut may take the following value:

**SELFMIM**
: for a MIM (metal) type inductor.

## Error

**"GENLIB_LOSELF impossible : missing GENLIB_DEF_LOFIG"**

: No figure has been yet specified by a call to **DEF_LOFIG** . So it isn't possible to add anything. you must call **DEF_LOFIG** before any other netlist call.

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

 /∗ Save all that on disk ∗/
  GENLIB_SAVE_LOFIG() ;

 return 0 ;
}
```

## See Also

**[genlib](https://linux.die.net/man/1/genlib)** (1), **[genlib_bus](https://linux.die.net/man/3/genlib_bus)** (3), **[genlib_elm](https://linux.die.net/man/3/genlib_elm)** (3), **[genlib_loins](https://linux.die.net/man/3/genlib_loins)** (3), **[genlib_locon](https://linux.die.net/man/3/genlib_locon)** (3).

## Referenced By

**[genlib_set_loself](https://linux.die.net/man/3/genlib_set_loself)** (3)