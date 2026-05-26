---
title: rdup-crypt(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/rdup-crypt"
---

# rdup-crypt(1) - Linux man page

## Name

rdup-crypt - encrypt files received from **rdup -c**

## Synopsis

**rdup-crypt** *KEYFILE* [ *OPTION* ]

## Description

**rdup-crypt** , by default, encrypts the data it receives from **rdup** with the key contained in *KEYFILE* . The default algorithm used is blowfish

For example,

rdup -c list ~/Documents | rdup-crypt KEY | rdup-snap -c -b /tmp/storage

Note the *-c* option for **rdup-snap** . Also note that you cannot change the output FORMAT of **rdup-crypt** . The FORMAT used is rdup's default.

## Options

**-c**
: This option is ignored, **rdup-crypt** always works on the files' content. This "feature" was added because all rdup-util scripts have such an option.

**-d**
: Decrypt the files.

**-h**
: Show a short help message.

**-V**
: Show the version.

## See Also

***[rdup-gzip](https://linux.die.net/man/1/rdup-gzip)** (1)* , ***[rdup-snap](https://linux.die.net/man/1/rdup-snap)** (1)* and ***[mcrypt](https://linux.die.net/man/1/mcrypt)** (1)* .

## Referenced By

**[rdup-backups](https://linux.die.net/man/1/rdup-backups)** (1), **[rdup-backups](https://linux.die.net/man/8/rdup-backups)** (8) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEFdLyTKnBHtJCQRzE4KRF0o&pixel=true) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaT9ZUURQsXKGim43mHGtWaPPGH7LI9AGrP3WtTcCcOzdY7mV4en3XeMaTkI6gnZRBgVX8MhtQ2f8wzKhf5BTYwR8VOxOQ)