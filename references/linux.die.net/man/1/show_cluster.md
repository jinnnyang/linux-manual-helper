---
title: show_cluster(1) - Linux man page
source: "https://linux.die.net/man/1/show_cluster"
---

# show_cluster(1) - Linux man page

## Name

show:cluster - This command displays the cluster port.

## Synopsis

show:cluster

## Description

The show:cluster command displays the ports used for cluster communication. The show:cluster command takes no options.

## Example

When you execute the show:cluster command, you see results in the following format:

```
traffic_shell> show:cluster

Cluster Port ----------- 8086
Cluster RS Port -------- 8088
Cluster MC Port -------- 8089
traffic_shell>
```