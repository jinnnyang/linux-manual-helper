---
title: "xtgeterrordatabase(3): obtain error database - Linux man page"
source: "https://linux.die.net/man/3/xtgeterrordatabase"
---

# xtgeterrordatabase(3) - Linux man page

## Name

XtGetErrorDatabase, XtGetErrorDatabaseText - obtain error database

## Syntax

XrmDatabase *XtGetErrorDatabase(void);

void XtGetErrorDatabaseText(char * *name* , char * *type* , char * *class* , char * *default* , char * *buffer_return* , int *nbytes* );

## Arguments

*buffer_return*

: Specifies the buffer into which the error message is to be returned.

*class*

Specifies the resource class of the error message.

*default*

Specifies the default message to use.

*name*

*type*

Specifies the name and type that are concatenated to form the resource name of the error message.

*nbytes*

Specifies the size of the buffer in bytes.

## Description

The *XtGetErrorDatabase* function has been superceded by *XtAppGetErrorDatabase* .

The *XtGetErrorDatabaseText* function has been superceded by *XtAppGetErrorDatabaseText* .

## See Also

**[xtappgeterrordatabase](https://linux.die.net/man/3/xtappgeterrordatabase)** (3) **[xtappgeterrordatabasetext](https://linux.die.net/man/3/xtappgeterrordatabasetext)** (3) *  
X Toolkit Intrinsics - C Language Interface  
Xlib - C Language X Interface*