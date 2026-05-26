---
title: "sysctl.conf(5): sysctl preload/config file - Linux man page"
source: "https://linux.die.net/man/5/sysctl.conf"
---

# sysctl.conf(5) - Linux man page

## Name

sysctl.conf - **[sysctl](https://linux.die.net/man/8/sysctl)** (8) preload/configuration file

## Description

*sysctl.conf* is a simple file containing sysctl values to be read in and set by **[sysctl](https://linux.die.net/man/8/sysctl)** (8). The syntax is simply as follows:

: 
  ```
  # comment
  ; comment
  
   token  =   value
  ```

Note that blank lines are ignored, and whitespace before and after a token or value is ignored, although a value can contain whitespace within. Lines which begin with a # or ; are considered comments and ignored.

## Example

```
# sysctl.conf sample
#

 kernel.domainname = example.com
; this one has a space which will be written to the sysctl!
  kernel.modprobe = /sbin/mod probe
```

## See Also

****[sysctl](https://linux.die.net/man/8/sysctl)** (8)**

## Author

George Staikos, <[staikos@0wned.org](mailto:staikos@0wned.org)>