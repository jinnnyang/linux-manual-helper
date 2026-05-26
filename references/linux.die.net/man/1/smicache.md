---
title: "smicache(1): caching method for use with libsmi - Linux man pageTemu"
source: "https://linux.die.net/man/1/smicache"
---

# smicache(1) - Linux man page

## Name

smicache - caching method for use with libsmi

## Synopsis

**smicache** [ **-Vh** ] [ **-d** *dir* ] [ **-p** *prefix* ] [ *mib* ]

## Description

The **smicache** program can be used by libsmi to fetch MIB modules that cannot be found in regular local MIB directories.

## Options

**-V**
: Show the smicache version and exit.

**-h**
: Show a help text and exit.

**-d** *dir*
: Write fetched module **file** (s) to directory *dir* .

**-p** *prefix*
: Use the URL prefix *prefix* for fetching modules.

*mib*
: The MIB module to be fetched.

Note that **smicache** is just a very simple script that builds on the wget program to retrieve files from URLs. It does not handle the file attributes of retrieved modules in any special way, so that you have to care about permissions in multi-user environments.

## Example

**Smicache** can be used by putting the following line into the global configuration file:

```
cache /usr/local/share/mibs/cache \
  /usr/local/bin/smicache \
  -d /usr/local/share/mibs/cache \
  -p http://www.ibr.cs.tu-bs.de/projects/libsmi/smicache/
```

You might want to chmod 1777 /usr/local/share/mibs/cache.

## See Also

The ***[libsmi](https://linux.die.net/man/3/libsmi)** (3)* project is documented at ***[http://www.ibr.cs.tu-bs.de/projects/libsmi/](http://www.ibr.cs.tu-bs.de/projects/libsmi/)** .*

***[smilint](https://linux.die.net/man/1/smilint)** (1)*

## Author

(C) 2001-2004 Frank Strauss, TU Braunschweig, Germany <[strauss@ibr.cs.tu-bs.de](mailto:strauss@ibr.cs.tu-bs.de)>  
'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEN7c56GLngYUuu_5JRt8g5M&pixel=true) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png) -31%  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png) -34%  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png) -32%  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png)