---
title: mem(4) - Linux man page
source: "https://linux.die.net/man/4/mem"
---

# mem(4) - Linux man page

## Name

mem, kmem, port - system memory, kernel memory and system ports

## Description

**mem** is a character device file that is an image of the main memory of the computer. It may be used, for example, to examine (and even patch) the system.

Byte addresses in **mem** are interpreted as physical memory addresses. References to nonexistent locations cause errors to be returned.

Examining and patching is likely to lead to unexpected results when read-only or write-only bits are present.

It is typically created by:

> mknod -m 660 /dev/mem c 1 1  
> chown root:kmem /dev/mem

The file **kmem** is the same as **mem** , except that the kernel virtual memory rather than physical memory is accessed.

It is typically created by:

> mknod -m 640 /dev/kmem c 1 2  
> chown root:kmem /dev/kmem

**port** is similar to **mem** , but the I/O ports are accessed.

It is typically created by:

> mknod -m 660 /dev/port c 1 4  
> chown root:mem /dev/port

## Files

*/dev/mem*  
*/dev/kmem*  
*/dev/port*

## See Also

***[chown](https://linux.die.net/man/1/chown)** (1)* , ***[mknod](https://linux.die.net/man/1/mknod)** (1)* , ***[ioperm](https://linux.die.net/man/2/ioperm)** (2)*

## Referenced By

**[biosdecode](https://linux.die.net/man/8/biosdecode)** (8), **[dmidecode](https://linux.die.net/man/8/dmidecode)** (8), **[ownership](https://linux.die.net/man/8/ownership)** (8), **[vpddecode](https://linux.die.net/man/8/vpddecode)** (8), **[xisdnload](https://linux.die.net/man/1/xisdnload)** (1), **[xload](https://linux.die.net/man/1/xload)** (1)