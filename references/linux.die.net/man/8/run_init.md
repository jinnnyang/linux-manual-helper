---
title: run_init(8) - Linux man page
source: "https://linux.die.net/man/8/run_init"
---

# run_init(8) - Linux man page

## Name

run_init - run an init script in the proper SELinux context

## Synopsis

**run_init** *SCRIPT* [[ *ARGS* ]...]

## Description

Run a init script under the proper context, which is specified in /etc/selinux/POLICYTYPE/contexts/initrc_context.

## Files

/etc/passwd - user account information  
/etc/shadow - encrypted passwords and age information  
/etc/selinux/POLICYTYPE/contexts/initrc_context - contains the context to run init scripts under

## See Also

**newrole** (1), **runcon** (1)

## Authors

```
Wayne Salamon (wsalamon@tislabs.com)
Dan Walsh (dwalsh@redhat.com)
```

## Referenced By

**[run_init_selinux](https://linux.die.net/man/8/run_init_selinux)** (8)