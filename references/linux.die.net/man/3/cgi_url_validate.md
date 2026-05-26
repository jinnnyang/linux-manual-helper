---
title: cgi_url_validate(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/cgi_url_validate"
---

# cgi_url_validate(3) - Linux man page

## Name

cgi_url_validate - validate that url is of an allowed format

## Synopsis

```
#include <cgi/cgi.h>

NEOERR *cgi_url_validate (const char *buf, char **esc);
```

## Arguments

buf - a 0 terminated string

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEBpUGwymihowRI8hhgODqCA&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/61c5d3d98b674b10855179abf6ae0b97-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/61c5d3d98b674b10855179abf6ae0b97-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSZu5JagIoJHf743r8MbpuCbW1Xp6UcLjs8G_Ehn_LIGqA5D7dOeHVDra3tXsXNHXgbrlzbilY--hBtmaVRJWNTlWB4SA) cgi_url_validate will check that a URL starts with one of the accepted safe schemes. If not, it returns "#" as a safe substitute. Currently accepted schemes are *http, https,* ftp and mailto. It then html escapes the entire URL so that it is safe to insert in an href attribute.

## Return Value

esc - a newly allocated string

## See Also

***[cgi_debug_init](https://linux.die.net/man/3/cgi_debug_init)** (3)* , ***[cgi_parse](https://linux.die.net/man/3/cgi_parse)** (3)* , ***[cgi_destroy](https://linux.die.net/man/3/cgi_destroy)** (3)* , ***cgi_js_escape** (3)* , ***cgi_html_escape_strfunc** (3)* , ***cgi_register_strfuncs** (3)* , ***[cgi_output](https://linux.die.net/man/3/cgi_output)** (3)* , ***parse_rfc2388** (3)* , ***cgi_url_validate** (3)* , ***open_upload** (3)* , ***[cgi_cs_init](https://linux.die.net/man/3/cgi_cs_init)** (3)* , ***[cgi_url_escape_more](https://linux.die.net/man/3/cgi_url_escape_more)** (3)* , ***cgi_html_strip_strfunc** (3)* , ***[cgi_neo_error](https://linux.die.net/man/3/cgi_neo_error)** (3)* , ***[cgi_redirect](https://linux.die.net/man/3/cgi_redirect)** (3)* , ***[cgi_filehandle](https://linux.die.net/man/3/cgi_filehandle)** (3)* , ***[cgi_register_parse_cb](https://linux.die.net/man/3/cgi_register_parse_cb)** (3)* , ***[cgi_url_escape](https://linux.die.net/man/3/cgi_url_escape)** (3)* , ***[cgi_init](https://linux.die.net/man/3/cgi_init)** (3)* , ***[cgi_redirect_uri](https://linux.die.net/man/3/cgi_redirect_uri)** (3)* , ***[cgi_cookie_clear](https://linux.die.net/man/3/cgi_cookie_clear)** (3)* , ***[cgi_url_unescape](https://linux.die.net/man/3/cgi_url_unescape)** (3)* , ***[cgi_vredirect](https://linux.die.net/man/3/cgi_vredirect)** (3)* , ***[cgi_display](https://linux.die.net/man/3/cgi_display)** (3)* , ***cgi_html_ws_strip** (3)* , ***[cgi_error](https://linux.die.net/man/3/cgi_error)** (3)* , ***[cgi_cookie_set](https://linux.die.net/man/3/cgi_cookie_set)** (3)* , ***cgi_text_html_strfunc** (3)* , **cgi_cookie_authority**

## Referenced By

**[cgi_cookie_authority](https://linux.die.net/man/3/cgi_cookie_authority)** (3)