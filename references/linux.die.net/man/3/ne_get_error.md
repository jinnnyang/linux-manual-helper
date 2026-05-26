---
title: ne_get_error(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/ne_get_error"
---

# ne_get_error(3) - Linux man page

## Name

ne_get_error, ne_set_error - error handling for HTTP sessions

## Synopsis

```
#include <ne_session.h>
```

**const char *ne_get_error(ne_sesssion *** *session* **);**
**void ne_set_error(ne_sesssion *** *session* **, const char *** *format* **, ...);**

## Description

The session error string is used to store any human-readable error information associated with any errors which occur whilst using the HTTP session.

The **ne_get_error** function returns the current session error string. This string persists only until it is changed by a subsequent operation on the session. If localisation was enabled at build time, and if necessary enabled at run-time if necessary using ne_i18n_init, the returned string may have been translated into the user's current locale.

The **ne_set_error** function can be used to set a new session error string, using a **printf** -style format string interface.

## Return Value

**ne_set_error** returns a constant NUL-terminated string. In the default English locale, the returned string will *not* have a terminating "." period character.

## Examples

Retrieve the current error string:

: 
  ```
  ne_session *sess = ne_session_create(...);
  ...
  printf("Error was: %s\n", ne_get_error(sess));
  ```

Set a new error string:
: 
  ```
  ne_session *sess = ne_session_create(...);
  ...
  ne_set_error(sess, "Response missing header %s", "somestring");
  ```

## Author

**Joe Orton** <[neon@lists.manyfish.co.uk](mailto:neon@lists.manyfish.co.uk)>

: Author.

## Copyright

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEAC-_FxzS3UFZgQSdZj1bxw&pixel=true) ![https://img.kwcdn.com/product/fancy/d1325853-6718-4d09-a2de-c0663987e7a8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d1325853-6718-4d09-a2de-c0663987e7a8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/f53d5567-0223-4e99-a421-69b15946d242.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/f53d5567-0223-4e99-a421-69b15946d242.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fmket/a02ec990541b0560a05116ec9c9727a7.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fmket/a02ec990541b0560a05116ec9c9727a7.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/8198f60b76024c6fbc52c11a9fa08fef-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/8198f60b76024c6fbc52c11a9fa08fef-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaR-mB3lEpt--WJ9MHDWdy0Y1XaJ3SwxYOPVxLXgi86StRL-zsxOgXt2mIZgXO8bcWijhImMS1pUAkDd9VuGlikhA3G4KA)