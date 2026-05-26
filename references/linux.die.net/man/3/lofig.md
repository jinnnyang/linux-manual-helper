---
title: "lofig(3): mbk logical figure - Linux man page"
source: "https://linux.die.net/man/3/lofig"
---

# lofig(3) - Linux man page

## Name

lofig - mbk logical figure

## Description

The **lofig** is used to describe a hierarchical level of the logical view of a figure. The logical view is also called the netlist, for list of nets, because it represents the interconnections between elements of a cell.

The declarations needed to work on **lofig** are available in the header file *"/labo/include/mlo.h"* .

The following C structure supports the description of the netlist representation :

: 
  ```
  typedef struct lofig {
  ```
: 
  **struct lofig**
  
  **∗NEXT;**
  
  **struct chain**
  
  **∗MODELCHAIN;**
  
  **struct locon**
  
  **∗LOCON;**
  
  **struct losig**
  
  **∗LOSIG;**
  
  **struct ptype**
  
  **∗BKSIG;**
  
  **struct loins**
  
  **∗LOINS;**
  
  **struct lotrs**
  
  **∗LOTRS;**
  
  **struct lotrs**
  
  **∗LOCAP;**
  
  **struct lotrs**
  
  **∗LORES;**
  
  **struct lotrs**
  
  **∗LOSELF;**
  
  **char**
  
  **∗NAME;**
  
  **char**
  
  **MODE;**
  
  **struct ptype**
  
  **∗USER;**
: **} lofig_list;**

*NEXT*

Pointer to the next **lofig** loaded in ram.

*NAME*

Name of the figure. It identifies a figure (or *model* ), so it should be unique in order to warranty consistency of cells libraries. In order to ensure this consistency, the *NAME* field must be filled with the disk file name while parsing, and must be used as file name for driving.

*LOINS*

Pointer to the head of the list of instances being used for the model description. See **[loins](https://linux.die.net/man/3/loins)** (3) for details.

*LOCON*

Pointer to the head of the list of connectors (terminals) of the model. See **[locon](https://linux.die.net/man/3/locon)** (3) for details.

*LOSIG*

Pointer to the head of the list of signal of the model. See **[losig](https://linux.die.net/man/3/losig)** (3) for details.

*BKSIG*

Pointer to a hash table that contains arrays of *LOSIG* . It is only an other way to represent the same elements that in the list, but allows a faster access. The Mbk Logical Functions warranty the consitency between the two representations.

*LOTRS*

Pointer to the list of transistors belonging to the figure. It is to be noticed that transistors are not instances of a particular type.

*LOCAP*

Pointer to the list of capacitors belonging to the figure.

*LORES*

Pointer to the list of resistors belonging to the figure.

*LOSELF*

Pointer to the list of inductors belonging to the figure.

*MODE*

Caracter indicating the status of the figure in memory. This field can take two values :
**'A'**

all the cell is loaded in ram.

**'P'**

only information concerning the model interface is present, that means connectors, and signals linked to external connectors. All other lists are empty.

*MODELCHAIN*

Pointer to a chain list, see **[chain](https://linux.die.net/man/3/chain)** (3)
for details, of names. These are the names of the models that are at least instanciated once in the figure.
*USER*

Pointer to a ptype list, see **[ptype](https://linux.die.net/man/3/ptype)** (3) for details, that is a general purpose pointer used to share informations on the model.

## See Also

**mbk** (1), **[addlofig](https://linux.die.net/man/3/addlofig)** (3), **[getlofig](https://linux.die.net/man/3/getlofig)** (3), **[dellofig](https://linux.die.net/man/3/dellofig)** (3), **[loadlofig](https://linux.die.net/man/3/loadlofig)** (3), **[savelofig](https://linux.die.net/man/3/savelofig)** (3), **[loins](https://linux.die.net/man/3/loins)** (3), **[lotrs](https://linux.die.net/man/3/lotrs)** (3), **[locap](https://linux.die.net/man/3/locap)** (3), **[lores](https://linux.die.net/man/3/lores)** (3), **[loself](https://linux.die.net/man/3/loself)** (3), **[locon](https://linux.die.net/man/3/locon)** (3), **[losig](https://linux.die.net/man/3/losig)** (3), **[ptype](https://linux.die.net/man/3/ptype)** (3), **[chain](https://linux.die.net/man/3/chain)** (3), **[phfig](https://linux.die.net/man/3/phfig)** (3).

## Referenced By

**[addlocap](https://linux.die.net/man/3/addlocap)** (3), **[addlocon](https://linux.die.net/man/3/addlocon)** (3), **[addloins](https://linux.die.net/man/3/addloins)** (3), **[addlomodel](https://linux.die.net/man/3/addlomodel)** (3), **[addlores](https://linux.die.net/man/3/addlores)** (3), **[addloself](https://linux.die.net/man/3/addloself)** (3), **[addlosig](https://linux.die.net/man/3/addlosig)** (3), **[addlotrs](https://linux.die.net/man/3/addlotrs)** (3), **[dellocap](https://linux.die.net/man/3/dellocap)** (3), **[dellocon](https://linux.die.net/man/3/dellocon)** (3), **[delloins](https://linux.die.net/man/3/delloins)** (3), **[dellores](https://linux.die.net/man/3/dellores)** (3), **[delloself](https://linux.die.net/man/3/delloself)** (3), **[dellosig](https://linux.die.net/man/3/dellosig)** (3), **[dellotrs](https://linux.die.net/man/3/dellotrs)** (3), **[flattenlofig](https://linux.die.net/man/3/flattenlofig)** (3), **[freelomodel](https://linux.die.net/man/3/freelomodel)** (3), **[getlocap](https://linux.die.net/man/3/getlocap)** (3), **[getlocon](https://linux.die.net/man/3/getlocon)** (3), **[getloins](https://linux.die.net/man/3/getloins)** (3), **[getlomodel](https://linux.die.net/man/3/getlomodel)** (3), **[getlores](https://linux.die.net/man/3/getlores)** (3), **[getloself](https://linux.die.net/man/3/getloself)** (3), **[getlosig](https://linux.die.net/man/3/getlosig)** (3), **[givelosig](https://linux.die.net/man/3/givelosig)** (3), **[guessextdir](https://linux.die.net/man/3/guessextdir)** (3), **[lofigchain](https://linux.die.net/man/3/lofigchain)** (3), **[mlodebug](https://linux.die.net/man/3/mlodebug)** (3), **[restorealldir](https://linux.die.net/man/3/restorealldir)** (3), **[restoredirvbe](https://linux.die.net/man/3/restoredirvbe)** (3), **[rflattenlofig](https://linux.die.net/man/3/rflattenlofig)** (3), **[setlocap](https://linux.die.net/man/3/setlocap)** (3), **[setlores](https://linux.die.net/man/3/setlores)** (3), **[setloself](https://linux.die.net/man/3/setloself)** (3), **[unflattenlofig](https://linux.die.net/man/3/unflattenlofig)** (3), **[viewlo](https://linux.die.net/man/3/viewlo)** (3), **[viewlofig](https://linux.die.net/man/3/viewlofig)** (3)