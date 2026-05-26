---
title: cosfiletransfer_directory(3) - Linux man page
source: "https://linux.die.net/man/3/cosfiletransfer_directory"
---

# cosfiletransfer_directory(3) - Linux man page

## Name

CosFileTransfer_Directory - This module implements the OMG CosFileTransfer::Directory interface.

## Description

To get access to the record definitions for the structures use:  
*-include_lib("cosFileTransfer/include/*.hrl").*

This module also exports the functions described in:

> *
> : **CosFileTransfer_File**
> 
> *
> : CosPropertyService_PropertySetDef in the cosProperty application.

## Exports

list(Directory, Max) -> Return

> Types:
> : 
>   Directory = #objref  
>   Return = {ok, FileList, FileIterator}  
>   FileList = [File]  
>   File = FileIterator = #objref

> This operation returns a list, of length *Max* or less, containing Object References representing files or directories contained within the target Directory. If the amount of objects found is less than *Max* the returned Iterator will be a *NIL* object.