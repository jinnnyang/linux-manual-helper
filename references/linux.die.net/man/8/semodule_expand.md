---
title: semodule_expand(8) - Linux man page
source: "https://linux.die.net/man/8/semodule_expand"
---

# semodule_expand(8) - Linux man page

## Name

semodule_expand - Expand a SELinux policy module package.

## Synopsis

**semodule_expand [-V -c [version]] basemodpkg outputfile**

## Description

semodule_expand is a developer tool for manually expanding a base policy module package into a kernel binary policy file. This tool is not necessary for normal operation of SELinux. In normal operation, such expanding is performed internally by libsemanage in response to semodule commands. Base policy module packages can be created directly by semodule_package or by semodule_link (when linking together a set of packages into a single package).

## Options

**-V**

show version
**-c [version]**
: policy version to create

## See Also

****[checkmodule](https://linux.die.net/man/8/checkmodule)** (8), **[semodule_package](https://linux.die.net/man/8/semodule_package)** (8), **[semodule](https://linux.die.net/man/8/semodule)** (8), **[semodule_link](https://linux.die.net/man/8/semodule_link)** (8)** (8),

## Authors

```
This manual page was written by Dan Walsh <dwalsh@redhat.com>.
The program was written by Karl MacMillan <kmacmillan@tresys.com>, Joshua Brindle <jbrindle@tresys.com>
```