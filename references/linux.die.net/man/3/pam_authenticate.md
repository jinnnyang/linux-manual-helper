---
title: "pam_authenticate(3): account authentication - Linux man page"
source: "https://linux.die.net/man/3/pam_authenticate"
---

# pam_authenticate(3) - Linux man page

## Name

pam_authenticate - account authentication

## Synopsis

```
#include <security/pam_appl.h>
```

**int pam_authenticate(pam_handle_t *** *pamh* **, int** *flags* **);**

## Description

The **pam_authenticate** function is used to authenticate the user. The user is required to provide an authentication token depending upon the authentication service, usually this is a password, but could also be a finger print.

The PAM service module may request that the user enter their username vio the the conversation mechanism (see **[pam_start](https://linux.die.net/man/3/pam_start)** (3) and **[pam_conv](https://linux.die.net/man/3/pam_conv)** (3)). The name of the authenticated user will be present in the PAM item PAM_USER. This item may be recovered with a call to **[pam_get_item](https://linux.die.net/man/3/pam_get_item)** (3).

The *pamh* argument is an authentication handle obtained by a prior call to pam_start(). The flags argument is the binary or of zero or more of the following values:

PAM_SILENT

: Do not emit any messages.

PAM_DISALLOW_NULL_AUTHTOK
: The PAM module service should return PAM_AUTH_ERR if the user does not have a registered authentication token.

## Return Values

PAM_ABORT

: The application should exit immediately after calling **[pam_end](https://linux.die.net/man/3/pam_end)** (3) first.

PAM_AUTH_ERR
: The user was not authenticated.

PAM_CRED_INSUFFICIENT
: For some reason the application does not have sufficient credentials to authenticate the user.

PAM_AUTHINFO_UNVAIL
: The modules were not able to access the authentication information. This might be due to a network or hardware failure etc.

PAM_MAXTRIES
: One or more of the authentication modules has reached its limit of tries authenticating the user. Do not try again.

PAM_SUCCESS
: The user was successfully authenticated.

PAM_USER_UNKNOWN
: User unknown to authentication service.

## See Also

**[pam_start](https://linux.die.net/man/3/pam_start)** (3), **[pam_setcred](https://linux.die.net/man/3/pam_setcred)** (3), **[pam_chauthtok](https://linux.die.net/man/3/pam_chauthtok)** (3), **[pam_strerror](https://linux.die.net/man/3/pam_strerror)** (3), **[pam](https://linux.die.net/man/8/pam)** (8)

## Referenced By

**[pam](https://linux.die.net/man/3/pam)** (3), **[pam_acct_mgmt](https://linux.die.net/man/3/pam_acct_mgmt)** (3), **[pam_fail_delay](https://linux.die.net/man/3/pam_fail_delay)** (3), **[pam_filter](https://linux.die.net/man/8/pam_filter)** (8), **[pam_set_data](https://linux.die.net/man/3/pam_set_data)** (3), **[pam_sm_authenticate](https://linux.die.net/man/3/pam_sm_authenticate)** (3), **[pam_sm_setcred](https://linux.die.net/man/3/pam_sm_setcred)** (3)