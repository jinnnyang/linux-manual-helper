---
title: "locon(3): mbk logical connector - Linux man page"
source: "https://linux.die.net/man/3/locon"
---

# locon(3) - Linux man page

## Name

locon - mbk logical connector

## Description

The **locon** is used to describe a connector of the logical view

of a figure. Connectors are describing the cell interface, and are the link between its physical and logical views, so the names must be the same.
The declarations needed to work on **locon** are available in the header file *"/labo/include/mlo404.h"* , where ' *404* ' is the actual mbk version.

The following C structure supports the description of the logical connector :
: 
  ```
  typedef struct locon {
  ```
: 
  **struct locon**
  
  **∗NEXT;**
  
  **char**
  
  **∗NAME;**
  
  **struct losig**
  
  **∗SIG;**
  
  **void**
  
  **∗ROOT;**
  
  **char**
  
  **DIRECTION;**
  
  **char**
  
  **TYPE;**
  
  **struct ptype**
  
  **∗USER;**
: **} locon_list;**

*NEXT*

Pointer to the next **locon** of the list.

*NAME*

Name of the connector. It identifies the connector, so it should unique in a given logical figure. A logical connector with a given name correspond to the physical connector or connectors of this name.

*SIG*

Pointer to the signal linked to the connector. This signal is, of course, unique. See **[losig](https://linux.die.net/man/3/losig)** (3) for details.

*ROOT*

Pointer to the object it belongs to. This object may be either a **lofig** , or a **loins** , depending on the type of the connector. See **[lofig](https://linux.die.net/man/3/lofig)** (3) and **loins** for details.

*DIRECTION*

This indicates the way of the information going through the connector. Six directions are legal :
**IN**

input

**OUT**

output

**INOUT**

input and output

**UNKNOWN**

no information is available

**TRISTATE**

tristate output

**TRANSCV**

tristate output and input

*TYPE*

Character indicating if the connector
belongs to a model or an instance. It can take two values :

**EXTERNAL**

for figure connectors

**INTERNAL**

for instance connectors

The *TYPE* is needed to appropriatly cast the *ROOT* field, and must be approriatly filled by the parsers. A misuse of it may cause strange behaviours.

*USER*

Pointer to a ptype list, see **ptype** for details, that is a general purpose pointer used to share informations on the connector.

## See Also

****mbk** (1), **[mbk](https://linux.die.net/man/3/mbk)** (3), addlocon** (3), **[getlocon](https://linux.die.net/man/3/getlocon)** (3), **[dellocon](https://linux.die.net/man/3/dellocon)** (3), **[losig](https://linux.die.net/man/3/losig)** (3), **[ptype](https://linux.die.net/man/3/ptype)** (3), **[loins](https://linux.die.net/man/3/loins)** (3), **[lofig](https://linux.die.net/man/3/lofig)** (3).

## Referenced By

**[addlocap](https://linux.die.net/man/3/addlocap)** (3), **[addlocon](https://linux.die.net/man/3/addlocon)** (3), **[addlores](https://linux.die.net/man/3/addlores)** (3), **[addloself](https://linux.die.net/man/3/addloself)** (3), **[addlotrs](https://linux.die.net/man/3/addlotrs)** (3), **[addphcon](https://linux.die.net/man/3/addphcon)** (3), **[checkloconorder](https://linux.die.net/man/3/checkloconorder)** (3), **[guessextdir](https://linux.die.net/man/3/guessextdir)** (3), **[locap](https://linux.die.net/man/3/locap)** (3), **[lofigchain](https://linux.die.net/man/3/lofigchain)** (3), **[lores](https://linux.die.net/man/3/lores)** (3), **[loself](https://linux.die.net/man/3/loself)** (3), **[lotrs](https://linux.die.net/man/3/lotrs)** (3), **[mlodebug](https://linux.die.net/man/3/mlodebug)** (3), **[phcon](https://linux.die.net/man/3/phcon)** (3), **[restorealldir](https://linux.die.net/man/3/restorealldir)** (3), **[restoredirvbe](https://linux.die.net/man/3/restoredirvbe)** (3), **[sortlocon](https://linux.die.net/man/3/sortlocon)** (3), **[viewloinscon](https://linux.die.net/man/3/viewloinscon)** (3)