---
title: xpamacros(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/xpamacros"
---

# xpamacros(3) - Linux man page

## Name

**XPA Server Callback Macros**

## Synopsis

```
#include <xpa.h>

xpa_class, xpa_name, xpa_method, xpa_cmdfd, xpa_datafd,
xpa_sendian, xpa_cendian
```

## Description

Server routines have access to information about the XPA being called via the following macros (each of which takes the xpa handle as an argument):

```
macro                 explanation
------                -----------
xpa_class             class of this xpa
xpa_name              name of this xpa
xpa_method            method string (inet or local connect info)
xpa_cmdfd             fd of command socket
xpa_datafd            fd of data socket
xpa_sendian           endian-ness of server ("little" or "big")
xpa_cendian           endian-ness of client ("little" or "big"
```

The argument to these macros is the call_data pointer that is passed to the server procedure. This pointer should be type case to XPA in the server routine:

```
XPA xpa = (XPA)call_data;
```

The most important of these macros is *xpa_datafd()* . A server routine that sets "fillbuf=false" in receive_mode or send_mode can use this macro to perform I/O directly to/from the client, rather than using buf.

The xpa_cendian and xpa_sendian macros can be used together to determine if the data transferred from the client is byte swapped with respect to the server. Values for these macros are: "little", "big", or "?". In order to do a proper conversion, you still need to know the format of the data (i.e., byte swapping is dependent on the size of the data element being converted).

## See Also

See **xpa** (n) for a list of XPA help pages

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEEK_MgNZSl6SEv6yG2YJPDg&pixel=true) ![https://img.kwcdn.com/product/fmket/a02ec990541b0560a05116ec9c9727a7.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fmket/a02ec990541b0560a05116ec9c9727a7.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/8b937692-001e-4139-b44f-e6f54635e0d8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/8b937692-001e-4139-b44f-e6f54635e0d8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d1325853-6718-4d09-a2de-c0663987e7a8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d1325853-6718-4d09-a2de-c0663987e7a8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/f53d5567-0223-4e99-a421-69b15946d242.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/f53d5567-0223-4e99-a421-69b15946d242.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaR_cX-zPcbUPZ7bJ1lcxO-xOTozJeF0g-1Y2F8ZxpE6wYlkUEPy0p0AEhsVpYliSs67mygWloIIQpONO_U6PyeH_fQQ5A)