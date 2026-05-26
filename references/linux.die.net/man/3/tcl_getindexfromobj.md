---
title: tcl_getindexfromobj(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/tcl_getindexfromobj"
---

# tcl_getindexfromobj(3) - Linux man page

## Name

Tcl_GetIndexFromObj, Tcl_GetIndexFromObjStruct - lookup string in table of keywords

## Synopsis

```
#include <tcl.h>

 int
 Tcl_GetIndexFromObj ( interp, objPtr, tablePtr, msg, flags,
indexPtr )

int
 Tcl_GetIndexFromObjStruct ( interp, objPtr, structTablePtr, offset,
                          msg, flags, indexPtr )
```

## Arguments

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEBulD32HxhV0ZH81xg9F3JY&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/16e9ec8cc4564fe88b60d5c476e6a5a5-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/16e9ec8cc4564fe88b60d5c476e6a5a5-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-goods-image-g/transfer/36b46b1b/a9feffa7-974c-4a4e-bde0-c084bf6a704a.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-goods-image-g/transfer/36b46b1b/a9feffa7-974c-4a4e-bde0-c084bf6a704a.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/1f07be6a316043b7abe6eccf058e57c8-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/1f07be6a316043b7abe6eccf058e57c8-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)

Tcl_Interp **interp* (in)

Interpreter to use for error reporting; if NULL, then no message is provided on errors.

Tcl_Obj **objPtr* (in/out)

The string value of this object is used to search through *tablePtr* . The internal representation is modified to hold the index of the matching table entry.

const char ***tablePtr* (in)

An array of null-terminated strings. The end of the array is marked by a NULL string pointer.

const void **structTablePtr* (in)

An array of arbitrary type, typically some **struct** type. The first member of the structure must be a null-terminated string. The size of the structure is given by *offset* .

int *offset* (in)

The offset to add to structTablePtr to get to the next entry. The end of the array is marked by a NULL string pointer.

const char **msg* (in)

Null-terminated string describing what is being looked up, such as **option** . This string is included in error messages.

int *flags* (in)

OR-ed combination of bits providing additional information for operation. The only bit that is currently defined is **TCL_EXACT** .

int **indexPtr* (out)

The index of the string in *tablePtr* that matches the value of *objPtr* is returned here.

_________________________________________________________________

## Description

This procedure provides an efficient way for looking up keywords, switch names, option names, and similar things where the value of an object must be one of a predefined set of values. *ObjPtr* is compared against each of the strings in *tablePtr* to find a match. A match occurs if *objPtr* 's string value is identical to one of the strings in *tablePtr* , or if it is a non-empty unique abbreviation for exactly one of the strings in *tablePtr* and the **TCL_EXACT** flag was not specified; in either case the index of the matching entry is stored at **indexPtr* and **TCL_OK** is returned.

If there is no matching entry, **TCL_ERROR** is returned and an error message is left in *interp* 's result if *interp* is not NULL. *Msg* is included in the error message to indicate what was being looked up. For example, if *msg* is **option** the error message will have a form like " **bad option "firt": must be first, second, or third** ".

If **Tcl_GetIndexFromObj** completes successfully it modifies the internal representation of *objPtr* to hold the address of the table and the index of the matching entry. If **Tcl_GetIndexFromObj** is invoked again with the same *objPtr* and *tablePtr* arguments (e.g. during a reinvocation of a Tcl command), it returns the matching index immediately without having to redo the lookup operation. Note: **Tcl_GetIndexFromObj** assumes that the entries in *tablePtr* are static: they must not change between invocations. If the value of *objPtr* is the empty string, **Tcl_GetIndexFromObj** will treat it as a non-matching value and return **TCL_ERROR** .

**Tcl_GetIndexFromObjStruct** works just like **Tcl_GetIndexFromObj** , except that instead of treating *tablePtr* as an array of string pointers, it treats it as a pointer to the first string in a series of strings that have *offset* bytes between them (i.e. that there is a pointer to the first array of characters at *tablePtr* , a pointer to the second array of characters at *tablePtr* + *offset* bytes, etc.) This is particularly useful when processing things like **Tk_ConfigurationSpec** , whose string keys are in the same place in each of several array elements.

## See Also

Tcl_WrongNumArgs

## Keywords

index, object, table lookup