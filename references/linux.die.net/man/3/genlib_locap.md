---
title: genlib_locap(3) - Linux man page
source: "https://linux.die.net/man/3/genlib_locap"
---

# genlib_locap(3) - Linux man page

## Name

GENLIB_LOCAP - add a logical capacitor to the current netlist figure

## Synopsys

```
#include <genlib.h>

void GENLIB_LOCAP(type,capa,tcon,bcon,name)
char type ;
double capa ;
char ∗tcon, ∗bcon ;
char ∗name ;
```

## Parameters

*type*

Type of the capacitor to be created in the current figure

*capa*

Capacitance value.

*tcon, bcon*

Name of the signals on which the given capacitor connectors are to be linked. tcon is the top plate, bcon is the bottom plate.

*name*

Capacitor name. The unicity of the name is not checked.

## Description

**LOCAP** adds a logical capacitor to the current working figure. This capacitor has each of its pin logicaly linked to the adequat signal given as parameter. The *type* attribut may take the following values:

**CAPMIM**

for a MIM (metal/metal) type capacitor. The top plate (tcon) and the bottom plate (bcon) layers are different metal layers.
**CAPPNWELL**
: for a POLY/NWELL type capacitor. The top plate layer is POLY, the bottom plate is NWELL. Please note: this feature is not available in any technology.

## Error

**"GENLIB_LOCAP impossible : missing GENLIB_DEF_LOFIG"**

: No figure has been yet specified by a call to **DEF_LOFIG** . So it isn't possible to add anything. you must call **DEF_LOFIG** before any other netlist call.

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

 /∗ Save all that on disk ∗/
  GENLIB_SAVE_LOFIG() ;

 return 0 ;
}
```

## See Also

**[genlib](https://linux.die.net/man/1/genlib)** (1), **[genlib_bus](https://linux.die.net/man/3/genlib_bus)** (3), **[genlib_elm](https://linux.die.net/man/3/genlib_elm)** (3), **[genlib_loins](https://linux.die.net/man/3/genlib_loins)** (3), **[genlib_locon](https://linux.die.net/man/3/genlib_locon)** (3).

## Referenced By

**[genlib_set_locap](https://linux.die.net/man/3/genlib_set_locap)** (3)