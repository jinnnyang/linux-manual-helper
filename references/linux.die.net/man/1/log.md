---
title: log(1) - Linux man page
source: "https://linux.die.net/man/1/log"
---

# log(1) - Linux man page

## Name

**log** - logical representations for boolean functions and utilities.

## Description

**log** is a set of structures and functions that permits to manipulate several representations of boolean functions. Several programs and libraries of the *cao-vlsi cad tools* rest on the *log* package. Three different kind of functions are available for:

Hash table management
Prefixed representation for boolean functions
Ordered binary decision diagrams representation

## Example

Let's suppose that actual mbk version is 'nnn'. In order to use log, *libMutnnn.a* library must be called. *  
makefile* :  
HEADER = -I/labo/include  
LIB = -L/labo/lib -lMut -ltsh -labl -lbdd  
Each library can be called separatly. The "log.h" header file must be inserted in the files that use the functions or the structures defined in a library.

## See Also

**mbk** (1), **beh** (1),

## Author

L. BURGUN salle 30 T. 55-65 Universite P&M Curie - 4 pl. Jussieu - FRANCE

## Thanks

Thanks to P. REMY, F. PETROT, P. ALLEGRE and N. DICTUS.

## Referenced By

**[abl](https://linux.die.net/man/1/abl)** (1), **[abltobddcct](https://linux.die.net/man/3/abltobddcct)** (3), **[addlistbdd](https://linux.die.net/man/3/addlistbdd)** (3), **[applybdd](https://linux.die.net/man/3/applybdd)** (3), **[applybinbdd](https://linux.die.net/man/3/applybinbdd)** (3), **[bddtoablcct](https://linux.die.net/man/3/bddtoablcct)** (3), **[composebdd](https://linux.die.net/man/3/composebdd)** (3), **[constraintbdd](https://linux.die.net/man/3/constraintbdd)** (3), **[createnodetermbdd](https://linux.die.net/man/3/createnodetermbdd)** (3), **[destroybdd](https://linux.die.net/man/3/destroybdd)** (3), **[displaybdd](https://linux.die.net/man/3/displaybdd)** (3), **[gcnodebdd](https://linux.die.net/man/3/gcnodebdd)** (3), **[initializebdd](https://linux.die.net/man/3/initializebdd)** (3), **[markallbdd](https://linux.die.net/man/3/markallbdd)** (3), **[markbdd](https://linux.die.net/man/3/markbdd)** (3), **[notbdd](https://linux.die.net/man/3/notbdd)** (3), **[numbernodeallbdd](https://linux.die.net/man/3/numbernodeallbdd)** (3), **[numbernodebdd](https://linux.die.net/man/3/numbernodebdd)** (3), **[resetbdd](https://linux.die.net/man/3/resetbdd)** (3), **[simplifdconebdd](https://linux.die.net/man/3/simplifdconebdd)** (3), **[simplifdczerobdd](https://linux.die.net/man/3/simplifdczerobdd)** (3), **[supportchain_listbdd](https://linux.die.net/man/3/supportchain_listbdd)** (3), **[upvarbdd](https://linux.die.net/man/3/upvarbdd)** (3)