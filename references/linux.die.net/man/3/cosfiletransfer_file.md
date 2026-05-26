---
title: cosfiletransfer_file(3) - Linux man page
source: "https://linux.die.net/man/3/cosfiletransfer_file"
---

# cosfiletransfer_file(3) - Linux man page

## Name

CosFileTransfer_File - This module implements the OMG CosFileTransfer::File interface.

## Description

To get access to the record definitions for the structures use:  
*-include_lib("cosFileTransfer/include/*.hrl").*

This module also exports the functions described in:

> *
> : CosPropertyService_PropertySetDef in the cosProperty application.

## Exports

'_get_name'(File) -> string()

> Types:
> : 
>   File = #objref

> This read only attribute represents the target object's associated name.

'_get_complete_file_name'(File) -> string()

> Types:
> : 
>   File = #objref

> This read only attribute represents the target object's associated absolute name.

'_get_parent'(File) -> Directory

> Types:
> : 
>   File = Directory = #objref

> This read only attribute represents the target object's container. In some cases a *NIL* object will be returned.

'_get_associated_session'(File) -> FileTransferSession

> Types:
> : 
>   File = FileTransferSession = #objref

> This read only attribute represents the target object's associated *FileTransferSession* .