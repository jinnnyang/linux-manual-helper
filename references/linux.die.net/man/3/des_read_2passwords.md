---
title: des_read_2passwords(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/des_read_2passwords"
---

# des_read_2passwords(3) - Linux man page

## Name

des_read_password, des_read_2passwords, des_read_pw_string, des_read_pw - Compatibility user interface functions

## Synopsis

```
#include <openssl/des_old.h>

int des_read_password(DES_cblock *key,const char *prompt,int verify);
int des_read_2passwords(DES_cblock *key1,DES_cblock *key2,
       const char *prompt,int verify);

int des_read_pw_string(char *buf,int length,const char *prompt,int verify);
int des_read_pw(char *buf,char *buff,int size,const char *prompt,int verify);
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEHXWBwLymGKyooOgKLVXX7A&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTyzDVGJ4hZl9Tc5xis-byNKS9cShBJUXeErfagbiwWxynhe_48liJIYiFOhribNSkMtlNMRinbFYhAMnAaoZg66VgJaw)

The DES library contained a few routines to prompt for passwords. These aren't necessarely dependent on DES , and have therefore become part of the UI compatibility library.

*des_read_pw()* writes the string specified by *prompt* to standard output turns echo off and reads an input string from the terminal. The string is returned in *buf* , which must have spac for at least *size* bytes. If *verify* is set, the user is asked for the password twice and unless the two copies match, an error is returned. The second password is stored in *buff* , which must therefore also be at least *size* bytes. A return code of -1 indicates a system error, 1 failure due to use interaction, and 0 is success. All other functions described here use *des_read_pw()* to do the work.

*des_read_pw_string()* is a variant of *des_read_pw()* that provides a buffer for you if *verify* is set.

*des_read_password()* calls *des_read_pw()* and converts the password to a DES key by calling *DES_string_to_key()* ; *des_read_2password()* operates in the same way as *des_read_password()* except that it generates two keys by using the *DES_string_to_2key()* function.

## Notes

*des_read_pw_string()* is available in the MIT Kerberos library as well, and is also available under the name *EVP_read_pw_string()* .

## See Also

**[ui](https://linux.die.net/man/3/ui)** (3), **ui_create** (3)

## Author

Richard Levitte ([richard@levitte.org](mailto:richard@levitte.org)) for the OpenSSL project ([http://www.openssl.org](http://www.openssl.org/)).