---
title: "libtmpfilefd(3): create temporary unnamed file - Linux man pagetemu"
source: "https://linux.die.net/man/3/libtmpfilefd"
---

# libtmpfilefd(3) - Linux man page

## Name

pm_tmpfile_fd() - create a temporary unnamed file

## Synopsis

```
#include <netpbm/pm.h>
FILE *
pm_tmpfile_fd(void);
```

## Example

This simple example creates a temporary file, writes 'hello world' to it, then reads back and prints those contents.

```
#include <netpbm/pm.h>
int fd;
fd = pm_tmpfile();
write(fd, 'hello world\n', 17);
lseek(fd, 0, SEEK_SET);
read(fd, buffer, sizeof(buffer));
fprintf(STDOUT, 'temp file contains '%s'\n', buffer);
close(fd);
```

## Description

This library function is part of ***Netpbm** (1)* .

**pm_tmpfile_fd()** is analogous to **pm_tmpfile()** (1). **The** only **difference** is that it opens the file as a low level file, as **open()** would, rather than as a stream, as **fopen()** would.

If you need to refer to the temporary file by name, use **pm_make_tmpfile_fd()** instead.

## History

**pm_tmpfile()** was introduced in Netpbm 10.42 (March 2008).

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEMaR_6RBloeMcC19jRsUEy4&pixel=true) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/8dd48d52-d0b5-463c-8d8e-1a74cac6cc9c.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/8dd48d52-d0b5-463c-8d8e-1a74cac6cc9c.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)