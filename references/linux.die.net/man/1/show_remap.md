---
title: show_remap(1) - Linux man page
source: "https://linux.die.net/man/1/show_remap"
---

# show_remap(1) - Linux man page

## Name

show:remap - This command displays logging configuration information.

## Synopsis

show:remap

## Description

The show:remap command displays logging configuration information, including collation, management, format, and rolling configuration (see example below). The show:remap command takes no options.

## Example

When you execute the show:remap command, you see results in the following format (comments included with the format example):

```
traffic_shell> show:remap
remap.config rules
-------------------
(Displays rules from remap.config.)
traffic_shell>
```

## See Also

config:remap