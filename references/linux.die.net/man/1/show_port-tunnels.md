---
title: show_port-tunnels(1) - Linux man page
source: "https://linux.die.net/man/1/show_port-tunnels"
---

# show_port-tunnels(1) - Linux man page

## Name

show:port-tunnels - This command displays the ports through which the proxy may tunnel.

## Synopsis

show:port-tunnels

## Description

Execute the show:port-tunnels command to see the tunneling ports. The show:port- tunnels command takes no options.

## Example

When you execute the show:port-tunnels command, you see results in the following format:

```
traffic_shell> show:port-tunnels
server-other-ports -- NULL
To view the corresponding rule of the remap.config file in the following format
map tunnel://<proxy_ip>:<port_num>/tunnel://<dest_server>:<dest_port>
use show:remap
traffic_shell>
```

## See Also

config:port-tunnels, show:remap