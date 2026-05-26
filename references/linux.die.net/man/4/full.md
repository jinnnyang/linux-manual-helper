---
title: "full(4): always full device - Linux man pagetemu"
source: "https://linux.die.net/man/4/full"
---

# full(4) - Linux man page

## Name

full - always full device

## Configuration

If your system does not have */dev/full* created already, it can be created with the following commands:

```
mknod -m 666 /dev/full c 1 7
chown root:root /dev/full
```

## Description

File */dev/full* has major device number 1 and minor device number 7.

Writes to the */dev/full* device will fail with an **ENOSPC** error. This can be used to test how a program handles disk-full errors.

Reads from the */dev/full* device will return \0 characters.

Seeks on */dev/full* will always succeed.

## Files

/dev/full

## See Also

***[mknod](https://linux.die.net/man/1/mknod)** (1)* , ***[null](https://linux.die.net/man/4/null)** (4)* , ***[zero](https://linux.die.net/man/4/zero)** (4)* '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEBDZ_M8Bda9vTPRIjnJa5xU&pixel=true) ![https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/ca66420c-10ac-4a1b-9817-b621a9af084b.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/ca66420c-10ac-4a1b-9817-b621a9af084b.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/f53d5567-0223-4e99-a421-69b15946d242.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/f53d5567-0223-4e99-a421-69b15946d242.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQQKXm6NXAHfzjiWcFAi8BkNTP8pQ72vJnWfOBMX0WS4tL-1SdUnaHAxW2d2-vApJF0icse1j3F8Ttak9MFQPZ1KmNPIw)