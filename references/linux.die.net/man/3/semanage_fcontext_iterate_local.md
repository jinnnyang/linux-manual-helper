---
title: semanage_fcontext_iterate_local(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/semanage_fcontext_iterate_local"
---

# semanage_fcontext_iterate_local(3) - Linux man page

## Name

semanage_iterate - SELinux Management API

## Synopsis

The following iterate function is supported for any semanage record.  
Replace the function and object name as necessary.

**extern int ITERATE_FUNCTION (**  
**semanage_handle_t *** *handle* **,**  
**int (*handler) (**  
**const semanage_OBJECT_t *** *object* **,**  
**void *** *varg* **),**  
**void *** *handler_arg* **);**

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEALcb7C7d_QJUMbo1LijMAA&pixel=true) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/61c5d3d98b674b10855179abf6ae0b97-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/61c5d3d98b674b10855179abf6ae0b97-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/temu-avi/image-crop/e48a8d17-7b4f-4ab4-bd33-1eb91bd1576d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/temu-avi/image-crop/e48a8d17-7b4f-4ab4-bd33-1eb91bd1576d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRACpzPtm68Yzv9vdZW4ImSGzmjQwcwdJdKXj09fYIgAKPrNk17nff3D-VJQPA4nlIdg85S-qImjyQaqGAvxWZIhGjAow)

**Behavior:**
: 
  The iterate function will execute the specified handler over all objects in the selected location. An arbitrary argument can be passed into the handler function along with each object.
  
  The object passed in is property of the libsemanage library, and may not be modified or preserved - use **semanage_OBJECT_clone** if that is necessary.
  
  The handler code may not invoke any semanage write requests for the same object type (i.e. modifying the underlying store is not allowed). The iterate function is reentrant only while inside a transaction (see **semanage_begin_transaction** ). It is not safe to execute other semanage read or write requests within iterate if not inside a transaction. The handler may return -1 to signal error exit, 0 to signal continue, and 1 to signal successful exit early (the iterate function will stop accordingly).

**Parameters:**
: The *handle* is used to track persistent state across semanage calls, and for error reporting. The *handler* is the function to execute, with *handler_arg* as its second parameter, and each object as its first parameter.

**Requirements:**
: This function requires an semanage connection to be established (see ***semanage_connect** (3)* )

## Return Value

In case of failure, -1 is returned, and the semanage error callback is invoked, describing the error. Otherwise a non-negative integer is returned (a commit number). The same number will be returned by all other semanage object read calls until the next commit.

## See Also

***semanage_handle_create** (3)* , ***semanage_connect** (3)* ,

## Referenced By

**[semanage_fcontext](https://linux.die.net/man/3/semanage_fcontext)** (3)