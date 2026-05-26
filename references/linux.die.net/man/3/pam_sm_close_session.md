---
title: pam_sm_close_session(3) - Linux man page
source: "https://linux.die.net/man/3/pam_sm_close_session"
---

# pam_sm_close_session(3) - Linux man page

## Name

pam_sm_close_session - PAM service function to terminate session management

## Synopsis

```
#define PAM_SM_SESSION
 

 #include <security/pam_modules.h>
```

**PAM_EXTERN int pam_sm_close_session(pam_handle_t *** *pamh* **, int** *flags* **, int** *argc* **, const char **** *argv* **);**

## Description

The **pam_sm_close_session** function is the service module's implementation of the **[pam_close_session](https://linux.die.net/man/3/pam_close_session)** (3) interface.

This function is called to terminate a session. The only valid value for *flags* is zero or:

PAM_SILENT

: Do not emit any messages.

## Return Values

PAM_SESSION_ERR

: Cannot make/remove an entry for the specified session.

PAM_SUCCESS
: The session was successfully terminated.

## See Also

**[pam](https://linux.die.net/man/3/pam)** (3), **[pam_close_session](https://linux.die.net/man/3/pam_close_session)** (3), **pam_sm_close_session** (3), **[pam_strerror](https://linux.die.net/man/3/pam_strerror)** (3), **[pam](https://linux.die.net/man/8/pam)** (8)

## Referenced By

**[pam_debug](https://linux.die.net/man/8/pam_debug)** (8), **[pam_sm_open_session](https://linux.die.net/man/3/pam_sm_open_session)** (3)