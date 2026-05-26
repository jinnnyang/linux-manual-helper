---
title: "show_icp(1): This command displays ICP config - Linux man page"
source: "https://linux.die.net/man/1/show_icp"
---

# show_icp(1) - Linux man page

## Name

show:icp - This command displays ICP configuration.

## Synopsis

show:icp [peers]

## Description

The show:icp command displays ICP configuration settings, including connectivity and timeout and expiration values. The show:icp command takes no options.

## Options

The following option is supported for the show:icp command:

**peers**

The peers option describes ICP parent and sibling configuration.

## Examples

**Example 1. Displaying ICP configuration information**

```
traffic_shell> show:icp
ICP Mode Enabled ------- off
ICP Port --------------- 3130
ICP Multicast Enabled -- off
ICP Query Timeout ------ 2 s
traffic_shell>
```

**Example 2. Describing ICP parent and sibling configuration**

```
traffic_shell> show:icp peers
icp.config Rules
-------------------
###########################################################
#
# ICP Configuration -- Defines ICP parent/sibling configuration
#
#  Each line is formatted as follows with ":" separator for each field.
#    - hostname (string)           -- Identifier for entry
#    - host_ip_str (string)        -- decimal dot notation
#    - ctype (int)                 -- 1=Parent, 2=Sibling
#    - proxy_port (int)            -- TCP Port #
#    - icp_port (int)              -- UDP Port #
#    - multicast_member            -- 0=No 1=Yes
#    - multicast_ip_str (string)   -- decimal dot notation
#                                     224.0.0.0 - 239.255.255.255
#    - multicast_ttl (int)         -- (1 - 2; default 1)
#
# <host>:<host IP>:<ctype>:<proxy port>:<icp port>:<MC on>:<mc IP>:<MC ttl>:
#
# Example #1 (1 parent and 1 sibling):
# =========================================================
#     host1:209.1.33.10:1:8080:3130:0:0.0.0.0:1:
#     host2:209.1.33.11:2:8080:3130:0:0.0.0.0:1:
#
#
# Example #2 (1 parent and 1 sibling using MultiCast):
# =========================================================
#     host1:209.1.33.10:1:8080:3130:1:239.128.16.128:1:
#     host2:209.1.33.11:2:8080:3130:1:239.128.16.128:1:
traffic_shell>
```

## See Also

show:icp-stats, config:icp