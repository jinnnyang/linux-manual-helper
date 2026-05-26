---
title: show_security(1) - Linux man page
source: "https://linux.die.net/man/1/show_security"
---

# show_security(1) - Linux man page

## Name

show:security - This command displays key security port assignments and the clients and hosts that have access to Traffic Server and Traffic Server Manager.

## Synopsis

show:security

## Description

The show:security command displays the web interface This command takes no options.

## Example

When you execute the show:security command, you see results in the following format:

```
traffic_shell> show:security
Web Interface Port ----- 8081
Overseer Port ---------- 8082
Traffic Server Access
    (ip_allow.config contents)
traffic_shell>
```

## See Also

config:security