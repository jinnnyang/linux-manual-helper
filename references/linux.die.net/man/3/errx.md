---
title: "errx(3): formatted error messages - Linux man pagetemu"
source: "https://linux.die.net/man/3/errx"
---

# errx(3) - Linux man page

## Name

err, verr, errx, verrx, warn, vwarn, warnx, vwarnx - formatted error messages

## Synopsis

```
#include <err.h>

void err(int   eval  , const char *  fmt  , ...);

void errx(int   eval  , const char *  fmt  , ...);

void warn(const char *  fmt  , ...);

void warnx(const char *  fmt  , ...);

#include <stdarg.h>

void verr(int   eval  , const char *  fmt  , va_list   args  );

void verrx(int   eval  , const char *  fmt  , va_list   args  );

void vwarn(const char *  fmt  , va_list   args  );

void vwarnx(const char *  fmt  , va_list   args  );
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEDl5XJwvRp5WFHMnrVp_L8s&pixel=true) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/773720be-c13f-4546-84a4-ad099549ed2a.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/773720be-c13f-4546-84a4-ad099549ed2a.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/3479c51c64e9415692967e14534f0f12-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/3479c51c64e9415692967e14534f0f12-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSEV7UpbSJsiJL1FTsD-AoNCOh-7cvs6cGpq5mzS6QKgy1fi1P6EJLqedMxDTW2UMXXTysbos_YwlNmMtsSC-49bR26sw)

The **err** () and **warn** () family of functions display a formatted error message on the standard error output. In all cases, the last component of the program name, a colon character, and a space are output. If the *fmt* argument is not NULL, the **[printf](https://linux.die.net/man/3/printf)** (3)-like formatted error message is output. The output is terminated by a newline character.

The **err** (), **verr** (), **warn** (), and **vwarn** () functions append an error message obtained from **[strerror](https://linux.die.net/man/3/strerror)** (3) based on the global variable *errno* , preceded by another colon and space unless the *fmt* argument is NULL.

The **errx** () and **warnx** () functions do not append an error message.

The **err** (), **verr** (), **errx** (), and **verrx** () functions do not return, but exit with the value of the argument *eval* .

## Conforming To

These functions are nonstandard BSD extensions.

## Example

Display the current *errno* information string and exit:

: 
  ```
  if ((p = malloc(size)) == NULL)
      err(1, NULL);
  if ((fd = open(file_name, O_RDONLY, 0)) == -1)
      err(1, "%s", file_name);
  ```

Display an error message and exit:
: 
  ```
  if (tm.tm_hour < START_TIME)
      errx(1, "too early, wait until %s", start_time_string);
  ```

Warn of an error:
: 
  ```
  if ((fd = open(raw_device, O_RDONLY, 0)) == -1)
      warnx("%s: %s: trying the block device",
              raw_device, strerror(errno));
  if ((fd = open(block_device, O_RDONLY, 0)) == -1)
      err(1, "%s", block_device);
  ```

## See Also

**[error](https://linux.die.net/man/3/error)** (3), **[exit](https://linux.die.net/man/3/exit)** (3), **[perror](https://linux.die.net/man/3/perror)** (3), **[printf](https://linux.die.net/man/3/printf)** (3), **[strerror](https://linux.die.net/man/3/strerror)** (3)