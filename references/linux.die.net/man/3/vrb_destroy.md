---
title: "vrb_destroy(3): destroy virtual ring buffer - Linux man page"
source: "https://linux.die.net/man/3/vrb_destroy"
---

# vrb_destroy(3) - Linux man page

## Name

vrb_destroy - destroy a virtual ring buffer

## Library

**-lvrb**

## Synopsis

**#include <vrb.h>**

*vrb_p* **vrb_destroy** *(vrb_p* **vrb** *);*

## Description

**vrb_destroy** destroy an instance of a virtual ring buffer that was created by *****[vrb_new](https://linux.die.net/man/3/vrb_new)** (3)*** **.** When the calling program has no more need for the virtual ring buffer, *****vrb_destroy** (3)*** should be called to release all resources.

## Arguments

*vrb_p* **vrb**  
specifies the virtual ring buffer to be destroyed.

## Return Value

*int*  
On success, 0 is returned. On error, -1 is returned.

## Errors

If an error is returned, then *errno* will have the following value:

**EINVAL**
: An invalid virtual ring buffer pointer was given.

## See Also

***[vrb](https://linux.die.net/man/3/vrb)** (3)* , ***[vrb_capacity](https://linux.die.net/man/3/vrb_capacity)** (3)* , ***[vrb_data_len](https://linux.die.net/man/3/vrb_data_len)** (3)* , ***[vrb_data_ptr](https://linux.die.net/man/3/vrb_data_ptr)** (3)* , ***[vrb_get](https://linux.die.net/man/3/vrb_get)** (3)* , ***[vrb_get_min](https://linux.die.net/man/3/vrb_get_min)** (3)* , ***[vrb_give](https://linux.die.net/man/3/vrb_give)** (3)* , ***[vrb_init](https://linux.die.net/man/3/vrb_init)** (3)* , ***[vrb_init_opt](https://linux.die.net/man/3/vrb_init_opt)** (3)* , ***[vrb_is_empty](https://linux.die.net/man/3/vrb_is_empty)** (3)* , ***[vrb_is_full](https://linux.die.net/man/3/vrb_is_full)** (3)* , ***[vrb_is_not_empty](https://linux.die.net/man/3/vrb_is_not_empty)** (3)* , ***[vrb_is_not_full](https://linux.die.net/man/3/vrb_is_not_full)** (3)* , ***[vrb_move](https://linux.die.net/man/3/vrb_move)** (3)* , ***[vrb_new](https://linux.die.net/man/3/vrb_new)** (3)* , ***[vrb_new_opt](https://linux.die.net/man/3/vrb_new_opt)** (3)* , ***[vrb_put](https://linux.die.net/man/3/vrb_put)** (3)* , ***[vrb_put_all](https://linux.die.net/man/3/vrb_put_all)** (3)* , ***[vrb_read](https://linux.die.net/man/3/vrb_read)** (3)* , ***[vrb_read_min](https://linux.die.net/man/3/vrb_read_min)** (3)* , ***[vrb_resize](https://linux.die.net/man/3/vrb_resize)** (3)* , ***[vrb_space_len](https://linux.die.net/man/3/vrb_space_len)** (3)* , ***[vrb_space_ptr](https://linux.die.net/man/3/vrb_space_ptr)** (3)* , ***[vrb_take](https://linux.die.net/man/3/vrb_take)** (3)* , ***[vrb_uninit](https://linux.die.net/man/3/vrb_uninit)** (3)* , ***[vrb_write](https://linux.die.net/man/3/vrb_write)** (3)* , ***[vrb_write_min](https://linux.die.net/man/3/vrb_write_min)** (3)*