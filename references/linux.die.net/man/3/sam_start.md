---
title: "sam_start(3): Start health checking - Linux man page"
source: "https://linux.die.net/man/3/sam_start"
---

# sam_start(3) - Linux man page

## Name

sam_start - Start health checking

## Synopsis

**#include <corosync/sam.h>**

**cs_error_t sam_start (void);**

## Description

The **sam_start** function is used to start health checking of application. After calling this function, the active process needs to send healthchecks within the registered time interval by calling ****[sam_hc_send](https://linux.die.net/man/3/sam_hc_send)** (3)** . If event driven healthchecking is configured by calling ****[sam_register](https://linux.die.net/man/3/sam_register)** (3)** , an internal thread will be created and send health check confirmations four times per *time_interval* .

Application must be registered by calling ****[sam_register](https://linux.die.net/man/3/sam_register)** (3)** before this function can be called.

An application can always stop health checking by calling the ****[sam_stop](https://linux.die.net/man/3/sam_stop)** (3)** function.

## Return Value

This call return CS_OK value if successful, otherwise and error is returned.

## Errors

CS_ERR_BAD_HANDLE

: component was not registered by calling ****[sam_register](https://linux.die.net/man/3/sam_register)** (3)** function.

## See Also

**[sam_hc_send](https://linux.die.net/man/3/sam_hc_send)** (3), **[sam_stop](https://linux.die.net/man/3/sam_stop)** (3), **[sam_register](https://linux.die.net/man/3/sam_register)** (3), **[sam_hc_callback_register](https://linux.die.net/man/3/sam_hc_callback_register)** (3)

## Referenced By

**[sam_initialize](https://linux.die.net/man/3/sam_initialize)** (3), **[sam_overview](https://linux.die.net/man/8/sam_overview)** (8)