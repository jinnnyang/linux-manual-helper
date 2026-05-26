---
title: "ansible-playbook(1): run ansible playbook - Linux man page"
source: "https://linux.die.net/man/1/ansible-playbook"
---

# ansible-playbook(1) - Linux man page

## Name

ansible-playbook - run an ansible playbook

## Synopsis

ansible-playbook <filename.yml> ... [options]

## Description

**Ansible playbooks** are a configuration and multinode deployment system. Ansible-playbook is the tool used to run them. See the project home page (link below) for more information.

## Arguments

**filename.yml**

: The names of one or more YAML format files to run as ansible playbooks.

## Options

**-v** , **--verbose**

: Verbose mode, more output from successful actions will be shown. Give up to three times for more output.

**-i** *PATH* , **--inventory=** *PATH*
: The *PATH* to the inventory hosts file, which defaults to */etc/ansible/hosts* .

**-M** *DIRECTORY* , **--module-path=** *DIRECTORY*
: The *DIRECTORY* to load modules from. The default is */usr/share/ansible* .

**-e** *VARS* , **--extra-vars=** *VARS*
: Extra variables to inject into a playbook, in key=value key=value format.

**-f** *NUM* , **--forks=** *NUM*
: Level of parallelism. *NUM* is specified as an integer, the default is 5.

**-k** , **--ask-pass**
: Prompt for the SSH password instead of assuming key-based authentication with ssh-agent.

**-K** , **--ask-sudo-pass**
: Prompt for the password to use for playbook plays that request sudo access, if any.

**-U** , *SUDO_USER* , **--sudo-user=** *SUDO_USER*
: Desired sudo user (default=root).

**-T** *SECONDS* , **--timeout=** *SECONDS*
: Connection timeout to use when trying to talk to hosts, in *SECONDS* .

**-s** , **--sudo**
: Force all plays to use sudo, even if not marked as such.

**-u** *USERNAME* , **--remote-user=** *USERNAME*
: Use this remote user name on playbook steps that do not indicate a user name to run as.

**-c** *CONNECTION* , **--connection=** *CONNECTION*
: Connection type to use. Possible options are *paramiko* (SSH), *ssh* , and *local* . *local* is mostly useful for crontab or kickstarts.

**-l** *SUBSET* , **--limit=** *SUBSET*
: Further limits the selected host/group patterns.

## Environment

The following environment variables may specified.

ANSIBLE_HOSTS - Override the default ansible hosts file

ANSIBLE_LIBRARY - Override the default ansible module library path

## Files

/etc/ansible/hosts - Default inventory file

/usr/share/ansible/ - Default module library

/etc/ansible/ansible.cfg - Config file, used if present

~/.ansible.cfg - User config file, overrides the default config if present

## Author

Ansible was originally written by Michael DeHaan. See the AUTHORS file for a complete list of contributors.

## Copyright

Copyright © 2012, Michael DeHaan

Ansible is released under the terms of the GPLv3 License.

## See Also

**[ansible](https://linux.die.net/man/1/ansible)** (1), **[ansible-pull](https://linux.die.net/man/1/ansible-pull)** (1)

Extensive documentation as well as IRC and mailing list info is available on the ansible home page: [https://ansible.github.com/](https://ansible.github.com/)

## Referenced By

**[ansible-doc](https://linux.die.net/man/1/ansible-doc)** (1)