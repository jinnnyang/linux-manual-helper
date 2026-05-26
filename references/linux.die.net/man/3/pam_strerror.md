---
title: pam_strerror(3) - Linux man page
source: "https://linux.die.net/man/3/pam_strerror"
---

# pam_strerror(3) - Linux man page

## Name

pam_strerror - return string describing PAM error code

## Synopsis

```
#include <security/pam_appl.h>
```

**const char *pam_strerror(pam_handle_t *** *pamh* **, int** *errnum* **);**

## Description

The **pam_strerror** function returns a pointer to a string describing the error code passed in the argument *errnum* , possibly using the LC_MESSAGES part of the current locale to select the appropriate language. This string must not be modified by the application. No library function will modify this string.

## Return Values

This function returns always a pointer to a string.

## See Also

**[pam](https://linux.die.net/man/8/pam)** (8)

## Referenced By

**[pam](https://linux.die.net/man/3/pam)** (3), **[pam_acct_mgmt](https://linux.die.net/man/3/pam_acct_mgmt)** (3), **[pam_authenticate](https://linux.die.net/man/3/pam_authenticate)** (3), **[pam_chauthtok](https://linux.die.net/man/3/pam_chauthtok)** (3), **[pam_close_session](https://linux.die.net/man/3/pam_close_session)** (3), **[pam_conv](https://linux.die.net/man/3/pam_conv)** (3), **[pam_end](https://linux.die.net/man/3/pam_end)** (3), **[pam_fail_delay](https://linux.die.net/man/3/pam_fail_delay)** (3), **[pam_get_data](https://linux.die.net/man/3/pam_get_data)** (3), **[pam_get_item](https://linux.die.net/man/3/pam_get_item)** (3), **[pam_get_user](https://linux.die.net/man/3/pam_get_user)** (3), **[pam_open_session](https://linux.die.net/man/3/pam_open_session)** (3), **[pam_putenv](https://linux.die.net/man/3/pam_putenv)** (3), **[pam_set_data](https://linux.die.net/man/3/pam_set_data)** (3), **[pam_set_item](https://linux.die.net/man/3/pam_set_item)** (3), **[pam_setcred](https://linux.die.net/man/3/pam_setcred)** (3), **[pam_sm_acct_mgmt](https://linux.die.net/man/3/pam_sm_acct_mgmt)** (3), **[pam_sm_authenticate](https://linux.die.net/man/3/pam_sm_authenticate)** (3), **[pam_sm_chauthtok](https://linux.die.net/man/3/pam_sm_chauthtok)** (3), **[pam_sm_close_session](https://linux.die.net/man/3/pam_sm_close_session)** (3), **[pam_sm_open_session](https://linux.die.net/man/3/pam_sm_open_session)** (3), **[pam_sm_setcred](https://linux.die.net/man/3/pam_sm_setcred)** (3), **[pam_start](https://linux.die.net/man/3/pam_start)** (3)