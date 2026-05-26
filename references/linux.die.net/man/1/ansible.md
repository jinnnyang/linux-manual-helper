---
title: "ansible(1): run command somewhere else - Linux man page"
source: "https://linux.die.net/man/1/ansible"
---

# ansible(1) - Linux man page

## Name

ansible - run a command somewhere else

## Synopsis

ansible <host-pattern> [-f forks] [-m module_name] [-a args]

## Description

**Ansible** is an extra-simple tool/framework/API for doing 'remote things' over SSH.

## Arguments

**host-pattern**

: A name of a group in the inventory file, a shell-like glob selecting hosts in inventory file, or any combination of the two separated by semicolons.

## Options

**-v** , **--verbose**

: Verbose mode, more output from successful actions will be shown. Give up to three times for more output.

**-i** *PATH* , **--inventory=** *PATH*
: The *PATH* to the inventory hosts file, which defaults to */etc/ansible/hosts* .

**-f** *NUM* , **--forks=** *NUM*
: Level of parallelism. *NUM* is specified as an integer, the default is 5.

**--private-key=** *PRIVATE_KEY_FILE*
: Use this file to authenticate the connection.

**-m** *NAME* , **--module-name=** *NAME*
: Execute the module called *NAME* .

**-M** *DIRECTORY* , **--module-path=** *DIRECTORY*
: The *DIRECTORY* to load modules from. The default is */usr/share/ansible* .

**-a** ' *ARGUMENTS* ', **--args=** ' *ARGUMENTS* '
: The *ARGUMENTS* to pass to the module.

**-k** , **--ask-pass**
: Prompt for the SSH password instead of assuming key-based authentication with ssh-agent.

**-K** , **--ask-sudo-pass**
: Prompt for the password to use with --sudo, if any

**-o** , **--one-line**
: Try to output everything on one line.

**-s** , **--sudo**
: Run the command as the user given by -u and sudo to root.

**-t** *DIRECTORY* , **--tree=** *DIRECTORY*
: Save contents in this output *DIRECTORY* , with the results saved in a file named after each host.

**-T** *SECONDS* , **--timeout=** *SECONDS*
: Connection timeout to use when trying to talk to hosts, in *SECONDS* .

**-B** *NUM* , **--background=** *NUM*
: Run commands in the background, killing the task after *NUM* seconds.

**-P** *NUM* , **--poll=** *NUM*
: Poll a background job every *NUM* seconds. Requires **-B** .

**-u** *USERNAME* , **--remote-user=** *USERNAME*
: Use this remote *USERNAME* instead of root.

**-U** *SUDO_USERNAME* , **--sudo-user=** *SUDO_USERNAME*
: Sudo to *SUDO_USERNAME* instead of root. Implies --sudo.

**-c** *CONNECTION* , **--connection=** *CONNECTION*
: Connection type to use. Possible options are *paramiko* (SSH), *ssh* , and *local* . *local* is mostly useful for crontab or kickstarts.

**-l** *SUBSET* , **--limit=** *SUBSET*
: Further limits the selected host/group patterns.

**-l** *~REGEX* , **--limit=** *~REGEX*
: Further limits hosts with a regex pattern.

## Inventory

Ansible stores the hosts it can potentially operate on in an inventory file. The syntax is one host per line. Groups headers are allowed and are included on their own line, enclosed in square brackets that start the line.

Ranges of hosts are also supported. For more information and additional options, see the documentation on [http://ansible.github.com/](http://ansible.github.com/).

## Files

/etc/ansible/hosts - Default inventory file

/usr/share/ansible/ - Default module library

/etc/ansible/ansible.cfg - Config file, used if present

~/.ansible.cfg - User config file, overrides the default config if present

## Environment

The following environment variables may specified.

ANSIBLE_HOSTS - Override the default ansible hosts file

ANSIBLE_LIBRARY - Override the default ansible module library path

ANSIBLE_CONFIG - Override the default ansible config file

## Author

Ansible was originally written by Michael DeHaan. See the AUTHORS file for a complete list of contributors.

## Copyright

Copyright © 2012, Michael DeHaan

Ansible is released under the terms of the GPLv3 License.

## See Also

**[ansible-playbook](https://linux.die.net/man/1/ansible-playbook)** (1), **[ansible-pull](https://linux.die.net/man/1/ansible-pull)** (1)

Extensive documentation as well as IRC and mailing list info is available on the ansible home page: [https://ansible.github.com/](https://ansible.github.com/)

## Referenced By

**[ansible-doc](https://linux.die.net/man/1/ansible-doc)** (1), **[ansible.add_host](https://linux.die.net/man/3/ansible.add_host)** (3), **[ansible.apt](https://linux.die.net/man/3/ansible.apt)** (3), **[ansible.apt_key](https://linux.die.net/man/3/ansible.apt_key)** (3), **[ansible.apt_repository](https://linux.die.net/man/3/ansible.apt_repository)** (3), **[ansible.assemble](https://linux.die.net/man/3/ansible.assemble)** (3), **[ansible.async_status](https://linux.die.net/man/3/ansible.async_status)** (3), **[ansible.authorized_key](https://linux.die.net/man/3/ansible.authorized_key)** (3), **[ansible.command](https://linux.die.net/man/3/ansible.command)** (3), **[ansible.copy](https://linux.die.net/man/3/ansible.copy)** (3), **[ansible.cron](https://linux.die.net/man/3/ansible.cron)** (3), **[ansible.debug](https://linux.die.net/man/3/ansible.debug)** (3), **[ansible.easy_install](https://linux.die.net/man/3/ansible.easy_install)** (3), **[ansible.ec2](https://linux.die.net/man/3/ansible.ec2)** (3), **[ansible.ec2_facts](https://linux.die.net/man/3/ansible.ec2_facts)** (3), **[ansible.facter](https://linux.die.net/man/3/ansible.facter)** (3), **[ansible.fail](https://linux.die.net/man/3/ansible.fail)** (3), **[ansible.fetch](https://linux.die.net/man/3/ansible.fetch)** (3), **[ansible.file](https://linux.die.net/man/3/ansible.file)** (3), **[ansible.fireball](https://linux.die.net/man/3/ansible.fireball)** (3), **[ansible.get_url](https://linux.die.net/man/3/ansible.get_url)** (3), **[ansible.git](https://linux.die.net/man/3/ansible.git)** (3), **[ansible.group](https://linux.die.net/man/3/ansible.group)** (3), **[ansible.group_by](https://linux.die.net/man/3/ansible.group_by)** (3), **[ansible.hg](https://linux.die.net/man/3/ansible.hg)** (3), **[ansible.hpilo_boot](https://linux.die.net/man/3/ansible.hpilo_boot)** (3), **[ansible.hpilo_facts](https://linux.die.net/man/3/ansible.hpilo_facts)** (3), **[ansible.hponcfg](https://linux.die.net/man/3/ansible.hponcfg)** (3), **[ansible.ini_file](https://linux.die.net/man/3/ansible.ini_file)** (3), **[ansible.lineinfile](https://linux.die.net/man/3/ansible.lineinfile)** (3), **[ansible.mail](https://linux.die.net/man/3/ansible.mail)** (3), **[ansible.mount](https://linux.die.net/man/3/ansible.mount)** (3), **[ansible.mysql_db](https://linux.die.net/man/3/ansible.mysql_db)** (3), **[ansible.mysql_user](https://linux.die.net/man/3/ansible.mysql_user)** (3), **[ansible.nagios](https://linux.die.net/man/3/ansible.nagios)** (3), **[ansible.network_facts](https://linux.die.net/man/3/ansible.network_facts)** (3), **[ansible.ohai](https://linux.die.net/man/3/ansible.ohai)** (3), **[ansible.pacman](https://linux.die.net/man/3/ansible.pacman)** (3), **[ansible.pause](https://linux.die.net/man/3/ansible.pause)** (3), **[ansible.ping](https://linux.die.net/man/3/ansible.ping)** (3), **[ansible.pip](https://linux.die.net/man/3/ansible.pip)** (3), **[ansible.pkgin](https://linux.die.net/man/3/ansible.pkgin)** (3), **[ansible.postgresql_db](https://linux.die.net/man/3/ansible.postgresql_db)** (3), **[ansible.postgresql_user](https://linux.die.net/man/3/ansible.postgresql_user)** (3), **[ansible.qemu_img](https://linux.die.net/man/3/ansible.qemu_img)** (3), **[ansible.raw](https://linux.die.net/man/3/ansible.raw)** (3), **[ansible.script](https://linux.die.net/man/3/ansible.script)** (3), **[ansible.seboolean](https://linux.die.net/man/3/ansible.seboolean)** (3), **[ansible.selinux](https://linux.die.net/man/3/ansible.selinux)** (3), **[ansible.service](https://linux.die.net/man/3/ansible.service)** (3), **[ansible.setup](https://linux.die.net/man/3/ansible.setup)** (3), **[ansible.shell](https://linux.die.net/man/3/ansible.shell)** (3), **[ansible.slurp](https://linux.die.net/man/3/ansible.slurp)** (3), **[ansible.subversion](https://linux.die.net/man/3/ansible.subversion)** (3), **[ansible.supervisorctl](https://linux.die.net/man/3/ansible.supervisorctl)** (3), **[ansible.svr4pkg](https://linux.die.net/man/3/ansible.svr4pkg)** (3), **[ansible.sysctl](https://linux.die.net/man/3/ansible.sysctl)** (3), **[ansible.template](https://linux.die.net/man/3/ansible.template)** (3), **[ansible.user](https://linux.die.net/man/3/ansible.user)** (3), **[ansible.vbox_facts](https://linux.die.net/man/3/ansible.vbox_facts)** (3), **[ansible.virt](https://linux.die.net/man/3/ansible.virt)** (3), **[ansible.virt_boot](https://linux.die.net/man/3/ansible.virt_boot)** (3), **[ansible.virt_facts](https://linux.die.net/man/3/ansible.virt_facts)** (3), **[ansible.vsphere_boot](https://linux.die.net/man/3/ansible.vsphere_boot)** (3), **[ansible.vsphere_facts](https://linux.die.net/man/3/ansible.vsphere_facts)** (3), **[ansible.wait_for](https://linux.die.net/man/3/ansible.wait_for)** (3), **[ansible.yum](https://linux.die.net/man/3/ansible.yum)** (3)