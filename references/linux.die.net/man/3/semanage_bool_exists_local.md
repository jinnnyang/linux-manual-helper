---
title: semanage_bool_exists_local(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/semanage_bool_exists_local"
---

# semanage_bool_exists_local(3) - Linux man page

## Name

semanage_exists - SELinux Management API

## Synopsis

The following exists function is supported for any semanage record.  
Replace the function and object name as necessary.

**extern int EXISTS_FUNCTION (**  
**semanage_handle_t *** *handle* **,**  
**const semanage_OBJECT_key_t *** *key* **,**  
**semanage_OBJECT_t **** *response* **);**

## Description

**Behavior:**
: The exists function will return 0 if a matching key is not found, and 1 otherwise.

**Parameters:**
: The *handle* is used to track persistent state across semanage calls, and for error reporting. The *key* identifies the object being checked. The result of the test will be stored in the address pointed by *response* The key is a property of the caller, and will not be stored or modified internally.

**Requirements:**
: This function requires an semanage connection to be established (see ***semanage_connect** (3)* )

## Return Value

In case of failure, -1 is returned, and the semanage error callback is invoked, describing the error. Otherwise a non-negative integer is returned (a commit number). The same number will be returned by all other read calls to the semanage database until the next commit.

## See Also

***semanage_handle_create** (3)* , ***semanage_connect** (3)* ,

## Referenced By

**[semanage_bool](https://linux.die.net/man/3/semanage_bool)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEKs0UbAkXfsNE6LGw7lVRfg&pixel=true) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/20150c20000/210c032e-44d8-4a52-a316-4f8aa788e4a5_1000x1000.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/20150c20000/210c032e-44d8-4a52-a316-4f8aa788e4a5_1000x1000.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/f53d5567-0223-4e99-a421-69b15946d242.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/f53d5567-0223-4e99-a421-69b15946d242.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fmket/a02ec990541b0560a05116ec9c9727a7.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fmket/a02ec990541b0560a05116ec9c9727a7.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)