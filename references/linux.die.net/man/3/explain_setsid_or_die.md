---
title: explain_setsid_or_die(3) - Linux man pageTemu
source: "https://linux.die.net/man/3/explain_setsid_or_die"
---

# explain_setsid_or_die(3) - Linux man page

## Name

explain_setsid_or_die - sets process group ID and report errors

## Synopsis

#include <libexplain/setsid.h>  
pid_t explain_setsid_or_die(void);  
pid_t explain_setsid_on_error(void);

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEEAe2Um6Gc60IkUXBkKaLfQ&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png) -31%  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSUvBzcBRX3JMiJ9PpjjVXQ_PCACM81SDUx8KUYTHRuEpvlsUAxi6zLIde3lWYjfC41ltS9q2so4vRVA5tdv23IzLQCtg)

The **explain_setsid_or_die** function is used to call the **[setsid](https://linux.die.net/man/2/setsid)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_setsid](https://linux.die.net/man/3/explain_setsid)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_setsid_on_error** function is used to call the **[setsid](https://linux.die.net/man/2/setsid)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_setsid](https://linux.die.net/man/3/explain_setsid)** (3) function, but still returns to the caller.

## Return Value

The **explain_setsid_or_die** function only returns on success, see **[setsid](https://linux.die.net/man/2/setsid)** (2) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_setsid_on_error** function always returns the value return by the wrapped **[setsid](https://linux.die.net/man/2/setsid)** (2) system call.

## Example

The **explain_setsid_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_setsid_or_die();
  ```

## See Also

**[setsid](https://linux.die.net/man/2/setsid)** (2)

: creates a session and sets the process group ID

**[explain_setsid](https://linux.die.net/man/3/explain_setsid)** (3)
: explain **[setsid](https://linux.die.net/man/2/setsid)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2011 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)