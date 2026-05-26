---
title: pam_vprompt(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/pam_vprompt"
---

# pam_vprompt(3) - Linux man page

## Name

pam_prompt, pam_vprompt - interface to conversation function

## Synopsis

```
#include <security/pam_ext.h>
```

**void pam_prompt(pam_handle_t *** *pamh* **, int** *style* **, char **** *response* **, const char *** *fmt* **,** *...* **);**
**void pam_vprompt(pam_handle_t *** *pamh* **, int** *style* **, char **** *response* **, const char *** *fmt* **, va_list** *args* **);**

## Description

The **pam_prompt** function constructs a message from the specified format string and arguments and passes it to the conversation function as set by the service. Upon successful return, *response* is set to point to a string returned from the conversation function. This string is allocated on heap and should be freed.

## Return Values

PAM_BUF_ERR

: Memory buffer error.

PAM_CONV_ERR
: Conversation failure.

PAM_SUCCESS
: Transaction was successful created.

PAM_SYSTEM_ERR
: System error.

## See Also

**[pam](https://linux.die.net/man/8/pam)** (8), **[pam_conv](https://linux.die.net/man/3/pam_conv)** (3)

## Standards

The **pam_prompt** and **pam_vprompt** functions are Linux-PAM extensions.

## Referenced By

**[pam_verror](https://linux.die.net/man/3/pam_verror)** (3) '9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEBaZ-ke2Z3L6alJj70sqszU&pixel=true) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/352c5713-7567-4f62-970e-87351cbe499b.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/352c5713-7567-4f62-970e-87351cbe499b.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/4d528d84-bcbb-45bf-97af-7fd3b89c2c4c.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/4d528d84-bcbb-45bf-97af-7fd3b89c2c4c.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)