---
title: lockdev(8) - Linux man page
source: "https://linux.die.net/man/8/lockdev"
---

# lockdev(8) - Linux man page

## Name

**lockdev** demonstrates functionality of liblockdev library.

## Synopsis

**/usr/sbin/lockdev** [< **operation** >] < **device** >

## Description

The **lockdev** command can perform one of the following operations:

**-l** - lock device with **dev_lock()** function

**-u** - unlock device with **dev_unlock()** function

**no operation** - test lock with **dev_testlock()**

function

## Return Values

Value dev_lock dev_unlock dev_testlock  
0 OK OK not locked  
1 locked other locked other locked  
2 EACCES  
3 EROFS  
4 EFAULT  
5 EINVAL  
6 ENAMETOOLONG  
7 ENOENT  
8 ENOTDIR  
9 ENOMEM  
10 ELOOP  
11 EIO  
255 error error error

## See Also

***[lockdev](https://linux.die.net/man/3/lockdev)** (3)* .

## Referenced By

**[lockdev_selinux](https://linux.die.net/man/8/lockdev_selinux)** (8)