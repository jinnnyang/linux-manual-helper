---
title: "sam_initialize(3): Initialize health checking - Linux man page"
source: "https://linux.die.net/man/3/sam_initialize"
---

# sam_initialize(3) - Linux man page

## Name

sam_initialize - Initialize health checking

## Synopsis

**#include <corosync/sam.h>**

**cs_error_t sam_initialize (int** *time_interval* **, sam_recovery_policy_t** *recovery_policy* );

## Description

The **sam_initialize** function is used to initialize health checking of a process.

Application can have only one instance of SAM. This function must be called before any other of SAM functions. It is recommended to initialize before the process begins any process initialization.

The *time_interval* parameter is a timeout in milliseconds before taking recovery action after having not received a healthcheck.

If *time_interval* parameter is zero, there is no time limit and no healthcheck must be sent by the process. In this operational mode, a process failure will continue to execute the recovery policy.

The *recovery_policy* is defined as type:

```
typedef enum {
```

: 
  SAM_RECOVERY_POLICY_QUIT = 1,
  
  SAM_RECOVERY_POLICY_RESTART = 2,

} sam_recovery_policy_t;

where
SAM_RECOVERY_POLICY_QUIT
: on failure, the process will terminate.

SAM_RECOVERY_POLICY_RESTART
: on failure, the process will restart.

To perform event driven healthchecking, ****[sam_register](https://linux.die.net/man/3/sam_register)** (3)** and ****[sam_start](https://linux.die.net/man/3/sam_start)** (3)** functions must called. Event driven healthchecking causes the duplicate standby process running the SAM serve rto periodically request healthchecks from the active process.

## Return Value

This call return CS_OK value if successful, otherwise and error is returned.

## Errors

CS_ERR_BAD_HANDLE

: can happened in case of double initialization.

CS_ERR_INVALID_PARAM
: *recovery_policy* has invalid value.

## See Also

**[sam_register](https://linux.die.net/man/3/sam_register)** (3), **[sam_start](https://linux.die.net/man/3/sam_start)** (3), **[sam_hc_callback_register](https://linux.die.net/man/3/sam_hc_callback_register)** (3)

## Referenced By

**[sam_finalize](https://linux.die.net/man/3/sam_finalize)** (3), **[sam_overview](https://linux.die.net/man/8/sam_overview)** (8), **[sam_warn_signal_set](https://linux.die.net/man/3/sam_warn_signal_set)** (3)