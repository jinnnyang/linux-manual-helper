---
title: "catgets(3): message from message catalog - Linux man pagetemu"
source: "https://linux.die.net/man/3/catgets"
---

# catgets(3) - Linux man page

## Name

catgets - get message from a message catalog

## Synopsis

```
#include <nl_types.h>char *catgets(nl_catd catalog, int set_numberint " message_number
,
              const char *message);
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEPWm70sXtz5jLWY5JNV63-A&pixel=true) ![https://img.kwcdn.com/product/open/5b5e3822feec402c827881fe61c9cd8e-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/5b5e3822feec402c827881fe61c9cd8e-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaR5UxApHEU9eaQv5c-4XW7D20qpXZtlxg52qe6rFjBoqOAtalOz8am5H8vOx1kkNtKgEQ2q0WsRzVG7QhNoa418YM519w) **catgets** () reads the message *message_number* , in set *set_number* , from the message catalog identified by *catalog* , where *catalog* is a catalog descriptor returned from an earlier call to ***[catopen](https://linux.die.net/man/3/catopen)** (3)* . The fourth argument, *message* , points to a default message string which will be returned by **catgets** () if the identified message catalog is not currently available. The message-text is contained in an internal buffer area and should be copied by the application if it is to be saved or modified. The return string is always terminated with a null byte.

## Return Value

On success, **catgets** () returns a pointer to an internal buffer area containing the null-terminated message string. On failure, **catgets** () returns the value *message* .

## Conforming to

POSIX.1-2001.

## Notes

These functions are only available in libc.so.4.4.4c and above. The Jan 1987 X/Open Portability Guide specifies a more subtle error return: *message* is returned if the message catalog specified by *catalog* is not available, while an empty string is returned when the message catalog is available but does not contain the specified message. These two possible error returns seem to be discarded in SUSv2 in favor of always returning *message* .

## See Also

***[catopen](https://linux.die.net/man/3/catopen)** (3)* , ***[setlocale](https://linux.die.net/man/3/setlocale)** (3)*

## Referenced By

**[fmtcheck](https://linux.die.net/man/3/fmtcheck)** (3), **[lynx](https://linux.die.net/man/1/lynx)** (1)