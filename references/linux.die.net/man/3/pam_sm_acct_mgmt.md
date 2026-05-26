---
title: pam_sm_acct_mgmt(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/pam_sm_acct_mgmt"
---

# pam_sm_acct_mgmt(3) - Linux man page

## Name

pam_sm_acct_mgmt - PAM service function for account management

## Synopsis

```
#define PAM_SM_ACCOUNT
 

 #include <security/pam_modules.h>
```

**PAM_EXTERN int pam_sm_acct_mgmt(pam_handle_t *** *pamh* **, int** *flags* **, int** *argc* **, const char **** *argv* **);**

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEGelFW6JasYKKU4zOm40vB4&pixel=true) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/766a105e69414ffda862a7a8e87dedad-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/766a105e69414ffda862a7a8e87dedad-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)

The **pam_sm_acct_mgmt** function is the service module's implementation of the **[pam_acct_mgmt](https://linux.die.net/man/3/pam_acct_mgmt)** (3) interface.

This function performs the task of establishing whether the user is permitted to gain access at this time. It should be understood that the user has previously been validated by an authentication module. This function checks for other things. Such things might be: the time of day or the date, the terminal line, remote hostname, etc. This function may also determine things like the expiration on passwords, and respond that the user change it before continuing.

Valid flags, which may be logically OR'd with *PAM_SILENT* , are:

PAM_SILENT

: Do not emit any messages.

PAM_DISALLOW_NULL_AUTHTOK
: Return **PAM_AUTH_ERR** if the database of authentication tokens for this authentication mechanism has a *NULL* entry for the user.

## Return Values

PAM_ACCT_EXPIRED

: User account has expired.

PAM_AUTH_ERR
: Authentication failure.

PAM_NEW_AUTHTOK_REQD
: The user's authentication token has expired. Before calling this function again the application will arrange for a new one to be given. This will likely result in a call to **pam_sm_chauthtok()** .

PAM_PERM_DENIED
: Permission denied.

PAM_SUCCESS
: The authentication token was successfully updated.

PAM_USER_UNKNOWN
: User unknown to password service.

## See Also

**[pam](https://linux.die.net/man/3/pam)** (3), **[pam_acct_mgmt](https://linux.die.net/man/3/pam_acct_mgmt)** (3), **[pam_sm_chauthtok](https://linux.die.net/man/3/pam_sm_chauthtok)** (3), **[pam_strerror](https://linux.die.net/man/3/pam_strerror)** (3), **[pam](https://linux.die.net/man/8/pam)** (8)

## Referenced By

**[pam_debug](https://linux.die.net/man/8/pam_debug)** (8)