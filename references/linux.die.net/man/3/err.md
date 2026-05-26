---
title: "err(3): formatted error messages - Linux man page"
source: "https://linux.die.net/man/3/err"
---

# err(3) - Linux man page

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

## Referenced By

**[bn](https://linux.die.net/man/3/bn)** (3), **[conf_modules_load_file](https://linux.die.net/man/3/conf_modules_load_file)** (3), **[dh](https://linux.die.net/man/3/dh)** (3), **[dsa](https://linux.die.net/man/3/dsa)** (3), **[err_clear_error](https://linux.die.net/man/3/err_clear_error)** (3), **[err_error_string](https://linux.die.net/man/3/err_error_string)** (3), **[err_get_error](https://linux.die.net/man/3/err_get_error)** (3), **[err_get_reason](https://linux.die.net/man/3/err_get_reason)** (3), **[err_load_strings](https://linux.die.net/man/3/err_load_strings)** (3), **[err_print_errors](https://linux.die.net/man/3/err_print_errors)** (3), **[err_put_error](https://linux.die.net/man/3/err_put_error)** (3), **[err_remove_state](https://linux.die.net/man/3/err_remove_state)** (3), **[err_set_mark](https://linux.die.net/man/3/err_set_mark)** (3), **[errno](https://linux.die.net/man/3/errno)** (3), **[errstr](https://linux.die.net/man/1/errstr)** (1), **[evp_digestsigninit](https://linux.die.net/man/3/evp_digestsigninit)** (3), **[evp_digestverifyinit](https://linux.die.net/man/3/evp_digestverifyinit)** (3), **[evp_signinit](https://linux.die.net/man/3/evp_signinit)** (3), **[evp_verifyinit](https://linux.die.net/man/3/evp_verifyinit)** (3), **[ssl_get_error](https://linux.die.net/man/3/ssl_get_error)** (3), **[ssl_load_error_strings](https://linux.die.net/man/3/ssl_load_error_strings)** (3), **[ssl_want_x509_lookup](https://linux.die.net/man/3/ssl_want_x509_lookup)** (3)