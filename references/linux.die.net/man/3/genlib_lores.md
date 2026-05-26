---
title: genlib_lores(3) - Linux man page
source: "https://linux.die.net/man/3/genlib_lores"
---

# genlib_lores(3) - Linux man page

## Name

GENLIB_LORES - add a logical resistor to the current netlist figure

## Synopsys

```
#include <genlib.h>

void GENLIB_LORES(type,resi,rcon1,rcon1,name)
char type ;
double resi ;
char ∗rcon1, ∗rcon1 ;
char ∗name ;
```

## Parameters

*type*

Type of the resistor to be created in the current figure

*resi*

Resistance value.

*rcon1, rcon1*

Name of the signals on which the given resistor connectors are to be linked.

*name*

Resistor name. The unicity of the name is not checked.

## Description

**LORES** adds a logical resistor to the current working figure. This resistor has each of its pin logicaly linked to the adequat signal given as parameter. For the time being, the *type* attribut may take the following value:

**RESMIM**

for a MIM (metal) type resistor.

## Error

**"GENLIB_LORES impossible : missing GENLIB_DEF_LOFIG"**

: No figure has been yet specified by a call to **DEF_LOFIG** . So it isn't possible to add anything. you must call **DEF_LOFIG** before any other netlist call.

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

 /∗ Save all that on disk ∗/
  GENLIB_SAVE_LOFIG() ;

 return 0 ;
}
```

## See Also

**[genlib](https://linux.die.net/man/1/genlib)** (1), **[genlib_bus](https://linux.die.net/man/3/genlib_bus)** (3), **[genlib_elm](https://linux.die.net/man/3/genlib_elm)** (3), **[genlib_loins](https://linux.die.net/man/3/genlib_loins)** (3), **[genlib_locon](https://linux.die.net/man/3/genlib_locon)** (3).

## Referenced By

**[genlib_set_lores](https://linux.die.net/man/3/genlib_set_lores)** (3)