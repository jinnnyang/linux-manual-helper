---
title: "smi_event(3): SMI identity info routines - Linux man page"
source: "https://linux.die.net/man/3/smi_event"
---

# smi_event(3) - Linux man page

## Name

smiGetEvent, smiGetFirstEvent, smiGetNextEvent - SMI identity information routines

## Synopsis

```
#include <smi.h>
smiGetEvent(SmiClass *smiClassPtr,char*"name);
smiGetFirstEvent(SmiClass *smiClassPtr);
smiGetNextEvent(SmiEvent *smiEventPtr);typedef struct SmiEvent {
    SmiIdentifier       name;
    SmiDecl             decl;
    SmiStatus           status;
    char                *description;
    char                *reference;
} SmiEvent;
```

## Description

These functions retrieve information on a SMIng event definition (SMIng).

**smiGetEvent(SmiClass *smiClassPtr, char *name)** returns a pointer to **struct SmiEvent** for the event with the given *name* in the given class( *smiClassPtr* ), or NULL if the event with the given name does not exist

**smiGetFirstEvent(SmiClass *smiClassPtr)** and **smiGetNextEvent(SmiEvent *smiEventPtr)** are used to iterate through the events of the class given by *smiClassPtr* . They return a pointer to **struct SmiEvent** that represents an event or NULL if there are no events left in the class, or error has occurred.

## Files

```
/usr/include/smi.h    SMI library header file
```

## See Also

***[libsmi](https://linux.die.net/man/3/libsmi)** (3)* , ***[smi_module](https://linux.die.net/man/3/smi_module)** (3)* , ***[smi_class](https://linux.die.net/man/3/smi_class)** (3)* , **smi.h**

## Author

(C) 2007 Kaloyan Kanev, Jacobs University, Germany <[k.kanev@jacobs-university.de](mailto:k.kanev@jacobs-university.de)>