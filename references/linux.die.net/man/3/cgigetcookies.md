---
title: "cgigetcookies(3): Returns list of cookies - Linux man pagetemu"
source: "https://linux.die.net/man/3/cgigetcookies"
---

# cgigetcookies(3) - Linux man page

## Name

cgiGetCookies - Returns a list of cookies

## Synopsys

```
#include <cgi.h>
char **cgiGetCookies (s_cgi *parms);
```

## Description

This routine returns a NULL terminated array of cookies that were transmitted by the client. To get the value of a cookie you'll have to use ***[cgigetcookie](https://linux.die.net/man/3/cgigetcookie)** (3)* . To free the allocated memory, use ***[cgifreelist](https://linux.die.net/man/3/cgifreelist)** (3)* .

## Return Value

On success a NULL terminated array of strings is returned. The last element is set to NULL. If an error occurred or if no cookies were available NULL is returned.

## Author

This CGI library is written by Martin Schulze <[joey@infodrom.north.de](mailto:joey@infodrom.north.de)>. If you have additions or improvements please get in touch with him.

## See Also

***[cgigetvalue](https://linux.die.net/man/3/cgigetvalue)** (3)* , ***[cgigetvariables](https://linux.die.net/man/3/cgigetvariables)** (3)* , ***[cgigetcookie](https://linux.die.net/man/3/cgigetcookie)** (3)* , ***[cgifreelist](https://linux.die.net/man/3/cgifreelist)** (3)* , ***[cgidebug](https://linux.die.net/man/3/cgidebug)** (3)* , ***[cgiheader](https://linux.die.net/man/3/cgiheader)** (3)* , ***[cgiinit](https://linux.die.net/man/3/cgiinit)** (3)* .

## Referenced By

**[cgifree](https://linux.die.net/man/3/cgifree)** (3), **[cgisetheader](https://linux.die.net/man/3/cgisetheader)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEAOYA7u0gRe6Q8WPggfyuHk&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRJu2ABC3za-NG8ipGFAqR2_fK6SuwowvUj2yqBr8IbrLA88QhlWAsNBVwnnAi8TClirtjyryg1RUu2wMIKU4OvExisDg)