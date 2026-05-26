---
title: mpathconf(8) - Linux man page
source: "https://linux.die.net/man/8/mpathconf"
---

# mpathconf(8) - Linux man page

## Name

mpathconf - A tool for configuring device-mapper-multipath

## Synopsis

**mpathconf** [ **commands** ] [ **options** ]

## Description

**mpathconf** is a utility that creates or modifies **/etc/multipath.conf.** It can enable or disable multipathing and configure some common options. **mpathconf** can also load the **dm_multipath** module, start and stop the **multipathd** daemon, and configure the **multipathd** service to start automatically or not. If **mpathconf** is called with no commands, it will display the current configuration.

The default options for mpathconf are **--with_module** and **--with_chkconfig.** The **--with_multipathd** option is not set by default. Enabling multipathing will load the **dm_multipath** module and chkconfig **multipathd** to start on the next boot, but it will not immediately start it. This is so that users can manually edit their config file if necessary, before starting **multipathd.**

If **/etc/multipath.conf** already exists, mpathconf will edit it. If it does not exist, mpathconf will use **/usr/share/doc/device-mapper-multipath-0.4.9/multipath.conf** as the starting file. This file has **user_friendly_names** set. If this file does not exist, mpathconf will create **/etc/multipath.conf** from scratch. For most users, this means that **user_friendly_names** will be set by default, unless they use the **--user_friendly_names n** command.

## Commands

**--enable**
: Removes any line that blacklists all device nodes from the **/etc/multipath.conf** blacklist section.

**--disable**
: Adds a line that blacklists all device nodes to the **/etc/multipath.conf** blacklist section. If no blacklist section exists, it will create one.

**--user_friendly_name { y | n }**
: If set to **y** , this adds the line **user_friendly_names yes** to the **/etc/multipath.conf** defaults section. If set to **n** , this removes the line, if present. This command can be used along with any other command.

**--find_multipaths { y | n }**
: If set to **y** , this adds the line **find_multipaths yes** to the **/etc/multipath.conf** defaults section. If set to **n** , this removes the line, if present. This command can be used aldong with any other command.

## Options

**--with_module { y | n }**
: If set to **y** , this runs **modprobe dm_multipath** to install the multipath modules. This option only works with the **--enable** command. This option is set to **y** by default.

**--with_multipathd { y | n }**
: If set to **y** , this runs **service multipathd start** to start the multipathd daemon on **--enable** , **service multipathd stop** to start the multipathd daemon on **--disable** , and **service multipathd reload** to reconfigure multipathd on **--user_frindly_names** and **--find_multipaths** . This option is set to **n** by default.

**--with_chkconfig { y | n }**
: If set to **y** , this runs **chkconfig multipathd on** to set multipathd to start automatically on **--enable** and **chkconfig multipathd off** to stop multipathd for starting automatically on **--disable** . This option is set to **y** by default.

## Files

**/etc/multipath.conf**

## See Also

***[multipath.conf](https://linux.die.net/man/5/multipath.conf)** (5)* , ***[chkconfig](https://linux.die.net/man/8/chkconfig)** (8)* , ***[modprobe](https://linux.die.net/man/8/modprobe)** (8)* , ***[multipath](https://linux.die.net/man/8/multipath)** (8)* , ***[multipathd](https://linux.die.net/man/8/multipathd)** (8)* , ***[service](https://linux.die.net/man/8/service)** (8)* ,

## Author

Benjamin Marzinski <[bmarzins@redhat.com](mailto:bmarzins@redhat.com)>