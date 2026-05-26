---
title: "phref(3): mbk physical reference - Linux man page"
source: "https://linux.die.net/man/3/phref"
---

# phref(3) - Linux man page

## Name

phref - mbk physical reference

## Description

The **phref** structure is used to describe a reference belonging to a symbolic layout model, see **[phfig](https://linux.die.net/man/3/phfig)** (3) for details. A reference allows to name a point anywhere in a given model. It may then be seen as a name, and not anymore as a couple of coordinates. References are mostly used for cell programming and multi-access connector representation.

The declarations needed to work on **phref** are available in the header file *"/labo/include/mph402.h"* , where ' *402* ' is the actual mbk version.

The following C structure supports the description of the reference :

: 
  ```
  typedef struct phref {
  ```
: 
  **struct phref**
  
  **∗NEXT;**
  
  **char**
  
  **∗FIGNAME;**
  
  **char**
  
  **∗NAME;**
  
  **long**
  
  **XREF,YREF;**
  
  **struct ptype**
  
  **∗USER;**
: **} phref_list;**

*NEXT*

Pointer to the next reference in the list.

*FIGNAME*

Kind of reference. Gives information about the possible uses of the object. Some *FIGNAME* are in use today :
**"ref_con"**

for multi-access connectors

**"ref_ref"**

for all other uses

*NAME*
Name of the reference. The refence is identified by its name, so it should be unique at a given hierarchical level.
*XREF, YREF*

Coordinates of the point beeing referenced.

*USER*

Pointer to a ptype list, see **[ptype](https://linux.die.net/man/3/ptype)** (3) for details, that is a general purpose pointer used to share informations on the reference.

## See Also

**mbk** (1), **[addphref](https://linux.die.net/man/3/addphref)** (3), **[getphref](https://linux.die.net/man/3/getphref)** (3), **[delphref](https://linux.die.net/man/3/delphref)** (3), **[phfig](https://linux.die.net/man/3/phfig)** (3), **[ptype](https://linux.die.net/man/3/ptype)** (3).

## Referenced By

**[genlib_reverse_phcon](https://linux.die.net/man/3/genlib_reverse_phcon)** (3), **[mphdebug](https://linux.die.net/man/3/mphdebug)** (3), **[phcon](https://linux.die.net/man/3/phcon)** (3), **[viewphref](https://linux.die.net/man/3/viewphref)** (3)