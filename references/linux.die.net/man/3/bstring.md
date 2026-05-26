---
title: "bstring(3): byte string operations - Linux man pagetemu"
source: "https://linux.die.net/man/3/bstring"
---

# bstring(3) - Linux man page

## Name

bcmp, bcopy, bzero, memccpy, memchr, memcmp, memcpy, memfrob, memmem, memmove, memset - byte string operations

## Synopsis

```
#include <string.h>
int bcmp(const void *s1, const void *s2, int n);
void bcopy(const void *src, void *dest, int n);
void bzero(void *s, int n);
void *memccpy(void *dest, const void *src, int c, size_t n);
void *memchr(const void *s, int c, size_t n);
int memcmp(const void *s1, const void *s2, size_t n);
void *memcpy(void *dest, const void *src, size_t n);
void *memfrob(void *s, size_t n);
void *memmem(const void *needle, size_t needlelen,             const void
*haystack, size_t haystacklen);
void *memmove(void *dest, const void *src, size_t n);
void *memset(void *s, int c, size_t n);
```

## Description

The byte string functions perform operations on strings (byte arrays) that are not necessarily null-terminated. See the individual man pages for descriptions of each function.

## Notes

The functions **bcmp** (), **bcopy** () and **bzero** () are obsolete. Use **memcmp** (), **memcpy** () and **memset** () instead.

## See Also

***[bcmp](https://linux.die.net/man/3/bcmp)** (3)* , ***[bcopy](https://linux.die.net/man/3/bcopy)** (3)* , ***[bzero](https://linux.die.net/man/3/bzero)** (3)* , ***[memccpy](https://linux.die.net/man/3/memccpy)** (3)* , ***[memchr](https://linux.die.net/man/3/memchr)** (3)* , ***[memcmp](https://linux.die.net/man/3/memcmp)** (3)* , ***[memcpy](https://linux.die.net/man/3/memcpy)** (3)* , ***[memfrob](https://linux.die.net/man/3/memfrob)** (3)* , ***[memmem](https://linux.die.net/man/3/memmem)** (3)* , ***[memmove](https://linux.die.net/man/3/memmove)** (3)* , ***[memset](https://linux.die.net/man/3/memset)** (3)*

## Referenced By

**[swab](https://linux.die.net/man/3/swab)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEN3gn-RfC0waohxAadg69lg&pixel=true) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/067979f5-acb1-4f75-af8a-48715d574e01.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/067979f5-acb1-4f75-af8a-48715d574e01.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaT3v2ZAmHbLWmy1ID3VeL0rSZZw_IcxKMst3tj6OSE2VsGRFxwUc9XMT58NRuDMRJ3QMJdGxNNXniZGpjOSuwJKdPy0-Q)