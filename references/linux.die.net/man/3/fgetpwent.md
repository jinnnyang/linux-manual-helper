---
title: "fgetpwent(3): password file entry - Linux man pageTemu"
source: "https://linux.die.net/man/3/fgetpwent"
---

# fgetpwent(3) - Linux man page

## Name

fgetpwent - get password file entry

## Synopsis

```
#include <stdio.h>
#include <sys/types.h>
#include <pwd.h>

struct passwd *fgetpwent(FILE *  stream  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**fgetpwent** (): _SVID_SOURCE

## Description

The **fgetpwent** () function returns a pointer to a structure containing the broken out fields of a line in the file *stream* . The first time it is called it returns the first entry; thereafter, it returns successive entries. The file referred to by *stream* must have the same format as */etc/passwd* (see **[passwd](https://linux.die.net/man/5/passwd)** (5)).

The *passwd* structure is defined in *<[pwd.h](https://linux.die.net/include/pwd.h)>* as follows:

: 
  ```
  struct passwd {
      char   *pw_name;       /* username */
      char   *pw_passwd;     /* user password */
      uid_t   pw_uid;        /* user ID */
      gid_t   pw_gid;        /* group ID */
      char   *pw_gecos;      /* real name */
      char   *pw_dir;        /* home directory */
      char   *pw_shell;      /* shell program */
  };
  ```

## Return Value

The **fgetpwent** () function returns a pointer to a *passwd* structure, or NULL if there are no more entries or an error occurs.

## Errors

**ENOMEM**

Insufficient memory to allocate *passwd* structure.

## Files

*/etc/passwd*

: password database file

## Conforming To

SVr4.

## See Also

**[endpwent](https://linux.die.net/man/3/endpwent)** (3), **[fgetpwent_r](https://linux.die.net/man/3/fgetpwent_r)** (3), **[fopen](https://linux.die.net/man/3/fopen)** (3), **[getpw](https://linux.die.net/man/3/getpw)** (3), **[getpwent](https://linux.die.net/man/3/getpwent)** (3), **[getpwnam](https://linux.die.net/man/3/getpwnam)** (3), **[getpwuid](https://linux.die.net/man/3/getpwuid)** (3), **[putpwent](https://linux.die.net/man/3/putpwent)** (3), **[setpwent](https://linux.die.net/man/3/setpwent)** (3), **[passwd](https://linux.die.net/man/5/passwd)** (5)

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESELPN15VVMhla8b8bSNKjvl8&pixel=true) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaS6gvB13zGShZlCb53DkM63AJc0j0m7hvtcb48iEIsrVSIcffW3A3lPcxxW3Gz-5y_3bsngkEiJpVkzaUKlW-fwTtyMjQ)