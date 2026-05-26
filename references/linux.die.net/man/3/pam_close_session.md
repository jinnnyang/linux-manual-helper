---
title: pam_close_session(3) - Linux man page
source: "https://linux.die.net/man/3/pam_close_session"
---

# pam_close_session(3) - Linux man page

## Name

pam_close_session - terminate PAM session management

## Synopsis

```
#include <security/pam_appl.h>
```

**int pam_close_session(pam_handle_t *** *pamh* **, int** *flags* **);**

## Description

The **pam_close_session** function is used to indicate that an authenticated session has ended. The session should have been created with a call to **[pam_open_session](https://linux.die.net/man/3/pam_open_session)** (3).

It should be noted that the effective uid, **[geteuid](https://linux.die.net/man/2/geteuid)** (2). of the application should be of sufficient privilege to perform such tasks as unmounting the user's home directory for example.

The flags argument is the binary or of zero or more of the following values:

PAM_SILENT

: Do not emit any messages.

## Return Values

PAM_ABORT

: General failure.

PAM_BUF_ERR
: Memory buffer error.

PAM_SESSION_ERR
: Session failure.

PAM_SUCCESS
: Session was successful terminated.

## See Also

**[pam_open_session](https://linux.die.net/man/3/pam_open_session)** (3), **[pam_strerror](https://linux.die.net/man/3/pam_strerror)** (3)

## Referenced By

**[pam](https://linux.die.net/man/3/pam)** (3), **[pam_filter](https://linux.die.net/man/8/pam_filter)** (8), **[pam_setcred](https://linux.die.net/man/3/pam_setcred)** (3), **[pam_sm_close_session](https://linux.die.net/man/3/pam_sm_close_session)** (3)