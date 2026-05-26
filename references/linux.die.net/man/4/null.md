---
title: "null(4): data sink - Linux man pagetemu"
source: "https://linux.die.net/man/4/null"
---

# null(4) - Linux man page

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

**[dmsetup](https://linux.die.net/man/8/dmsetup)** (8), **[gsisshd_config](https://linux.die.net/man/5/gsisshd_config)** (5), **[sshd_config](https://linux.die.net/man/5/sshd_config)** (5) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEH0nvyG-Q3mo8ASVoB1Jy3c&pixel=true) ![https://img.kwcdn.com/product/fancy/c7840b08-0ba8-42b4-8f1d-334cb461a88e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/c7840b08-0ba8-42b4-8f1d-334cb461a88e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaS9oeybwWvYTxXcADEW6atTG5xu3IoR0C4rLMTsU15KdpqKq3NO8IDCqMTVNklWqo2pwmTizAjRQtqF4_yQ0n7oxKys3Q)