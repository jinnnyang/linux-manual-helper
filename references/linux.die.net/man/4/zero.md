---
title: "zero(4): data sink - Linux man pagetemu"
source: "https://linux.die.net/man/4/zero"
---

# zero(4) - Linux man page

## Name

null, zero - data sink

## Description

Data written to a **null** or **zero** special file is discarded.

Reads from the **null** special file always return end of file (i.e., ***[read](https://linux.die.net/man/2/read)** (2)* returns 0), whereas reads from **zero** always return bytes containing zero (\0 characters).

**null** and **zero** are typically created by:

> mknod -m 666 /dev/null c 1 3  
> mknod -m 666 /dev/zero c 1 5  
> chown root:root /dev/null /dev/zero

## Files

*/dev/null*  
*/dev/zero*

## Notes

If these devices are not writable and readable for all users, many programs will act strangely.

## See Also

***[chown](https://linux.die.net/man/1/chown)** (1)* , ***[mknod](https://linux.die.net/man/1/mknod)** (1)* , ***[full](https://linux.die.net/man/4/full)** (4)*

## Referenced By

**[gsisshd_config](https://linux.die.net/man/5/gsisshd_config)** (5), **[sshd_config](https://linux.die.net/man/5/sshd_config)** (5) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEA1iHDqan-9WuyhrIIPdU2s&pixel=true) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRivHTQEZpAm7dJmhPiV4loJgZilkGh8A22JhrslssZKixQbhDYobTBaG0zzf03d6g71VfSpZ1rDET6XOyzqEYFV7d84w)