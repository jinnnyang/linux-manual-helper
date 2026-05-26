---
title: "chain(3): mbk lisp-like service structure - Linux man page"
source: "https://linux.die.net/man/3/chain"
---

# chain(3) - Linux man page

## Name

chain - mbk lisp-like service structure

## Description

The **chain** is used for any purpose, when a list of pointer is required. The use of this structure is strongly recommanded, when such a need occurs.

The declarations needed to work on **chain** are available in the header file *"/labo/include/mut315.h"* , where ' *315* ' is the actual mbk version.

The following C structure supports the description of the chain :

: 
  ```
  typedef struct chain {
  ```
: 
  **struct chain**
  
  **∗NEXT;**
  
  **void**
  
  **∗DATA;**
: **} chain_list;**

*NEXT*

Pointer to the next **chain** of the list.

*DATA*

Generic pointer used to point to any kind of object. Do not forget to cast the pointer back to its previous type when using this field.

Remark :

a specialized memory allocator has been built in order to create and free **chain_list** s, so absolutly avoid to create or free them an other way than through the access functions.

## See Also

**mbk** (1), **[addchain](https://linux.die.net/man/3/addchain)** (3), **[freechain](https://linux.die.net/man/3/freechain)** (3), **[delchain](https://linux.die.net/man/3/delchain)** (3).

## Referenced By

**[addloins](https://linux.die.net/man/3/addloins)** (3), **[addlosig](https://linux.die.net/man/3/addlosig)** (3), **[append](https://linux.die.net/man/3/append)** (3), **[getsigname](https://linux.die.net/man/3/getsigname)** (3), **[lofig](https://linux.die.net/man/3/lofig)** (3), **[losig](https://linux.die.net/man/3/losig)** (3), **[phfig](https://linux.die.net/man/3/phfig)** (3), **[reverse](https://linux.die.net/man/3/reverse)** (3)