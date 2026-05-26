---
title: "vrb_get_min(3): minimum data from VRB - Linux man page"
source: "https://linux.die.net/man/3/vrb_get_min"
---

# vrb_get_min(3) - Linux man page

## Name

vrb_get_min - get minimum data from a VRB

## Library

**-lvrb**

## Synopsis

**#include <vrb.h>**

*size_t* **vrb_get_min** *(vrb_p* **vrb** *, char ** **target** *, size_t* **minsize** *, size_t* **maxsize** *);*

## Description

**vrb_get_min** Get data from a virtual ring buffer and copy it to the space provider by the caller only if the minimum specified amount can be copied. If less data than the minimum is available, then no data is copied.

## Arguments

*vrb_p* **vrb**  
specifies which virtual ring buffer.

*char ** **target**  
specifies the location where to copy the data to.

*size_t* **minsize**  
specifies the minimum length of data that must be available to be copied.

*size_t* **maxsize**  
specifies the maximum length of data that can be obtained from the virtual ring buffer.

## Return Value

*size_t*  
The actual length of data copied is returned, which can be any value from the minimum size to the maximum size, or 0.

## Errors

If an error is returned, then *errno* will have the following value:

**EINVAL**
: An invalid virtual ring buffer pointer was specified, or the minimum request exceeds the buffer capacity and thus can never be satisfied.

## See Also

***[vrb](https://linux.die.net/man/3/vrb)** (3)* , ***[vrb_capacity](https://linux.die.net/man/3/vrb_capacity)** (3)* , ***[vrb_data_len](https://linux.die.net/man/3/vrb_data_len)** (3)* , ***[vrb_data_ptr](https://linux.die.net/man/3/vrb_data_ptr)** (3)* , ***[vrb_destroy](https://linux.die.net/man/3/vrb_destroy)** (3)* , ***[vrb_get](https://linux.die.net/man/3/vrb_get)** (3)* , ***[vrb_give](https://linux.die.net/man/3/vrb_give)** (3)* , ***[vrb_init](https://linux.die.net/man/3/vrb_init)** (3)* , ***[vrb_init_opt](https://linux.die.net/man/3/vrb_init_opt)** (3)* , ***[vrb_is_empty](https://linux.die.net/man/3/vrb_is_empty)** (3)* , ***[vrb_is_full](https://linux.die.net/man/3/vrb_is_full)** (3)* , ***[vrb_is_not_empty](https://linux.die.net/man/3/vrb_is_not_empty)** (3)* , ***[vrb_is_not_full](https://linux.die.net/man/3/vrb_is_not_full)** (3)* , ***[vrb_move](https://linux.die.net/man/3/vrb_move)** (3)* , ***[vrb_new](https://linux.die.net/man/3/vrb_new)** (3)* , ***[vrb_new_opt](https://linux.die.net/man/3/vrb_new_opt)** (3)* , ***[vrb_put](https://linux.die.net/man/3/vrb_put)** (3)* , ***[vrb_put_all](https://linux.die.net/man/3/vrb_put_all)** (3)* , ***[vrb_read](https://linux.die.net/man/3/vrb_read)** (3)* , ***[vrb_read_min](https://linux.die.net/man/3/vrb_read_min)** (3)* , ***[vrb_resize](https://linux.die.net/man/3/vrb_resize)** (3)* , ***[vrb_space_len](https://linux.die.net/man/3/vrb_space_len)** (3)* , ***[vrb_space_ptr](https://linux.die.net/man/3/vrb_space_ptr)** (3)* , ***[vrb_take](https://linux.die.net/man/3/vrb_take)** (3)* , ***[vrb_uninit](https://linux.die.net/man/3/vrb_uninit)** (3)* , ***[vrb_write](https://linux.die.net/man/3/vrb_write)** (3)* , ***[vrb_write_min](https://linux.die.net/man/3/vrb_write_min)** (3)*