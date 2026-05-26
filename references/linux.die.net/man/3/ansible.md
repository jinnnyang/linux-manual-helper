---
title: ansible.yum(3) - Linux man page
source: "https://linux.die.net/man/3/ansible.yum"
---

# ansible.yum(3) - Linux man page

## Name

yum - Manages packages with the I(yum) package manager

## Description

Will install, upgrade, remove, and list packages with the *yum* package manager.

## Options

disablerepo

: *repoid* of repositories to disable for the install/update operation These repos will not persist beyond the transaction Multiple repos separated with a ','(Added in Ansible version 0.9.)

enablerepo
: Repoid of repositories to enable for the install/update operation. These repos will not persist beyond the transaction multiple repos separated with a ','(Added in Ansible version 0.9.)

list

various non-idempotent commands for usage with /usr/bin/ansible and *not* playbooks. See examples.

name

package name, or package specifier with version, like name-1.0.(required)

state

whether to install (present, latest), or remove (absent) a package. *Choices* : present,latest,absent. (default: present)."

## Examples

```
yum name=httpd state=latest

yum name=httpd state=removed

yum name=httpd enablerepo=testing state=installed
```

## Author

Seth Vidal

## See Also

**[ansible](https://linux.die.net/man/1/ansible)** (1), [http://ansible.github.com/modules.html#yum](http://ansible.github.com/modules.html#yum)