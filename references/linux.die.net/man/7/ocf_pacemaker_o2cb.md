---
title: ocf_pacemaker_o2cb(7) - Linux man page
source: "https://linux.die.net/man/7/ocf_pacemaker_o2cb"
---

# ocf_pacemaker_o2cb(7) - Linux man page

## Name

ocf_pacemaker_o2cb - OCFS2 daemon resource agent

## Synopsis

[ **OCF_RESKEY_sysfs** =string] [ **OCF_RESKEY_configfs** =string] [ **OCF_RESKEY_stack** =string] [ **OCF_RESKEY_daemon_timeout** =string]

**o2cb** [start | stop | monitor | meta-data | validate-all]

## Description

This Resource Agent controls the userspace daemon needed by OCFS2.

## Supported Parameters

**OCF_RESKEY_sysfs** = string [/sys/fs]

: 
  Sysfs location
  
  Location where sysfs is mounted

**OCF_RESKEY_configfs** = string [/sys/kernel/config]
: 
  Configfs location
  
  Location where configfs is mounted

**OCF_RESKEY_stack** = string [pcmk]
: 
  Userspace stack
  
  Which userspace stack to use. Known values: pcmk, cman

**OCF_RESKEY_daemon_timeout** = string [10]
: 
  Daemon Timeout
  
  Number of seconds to allow the control daemon to come up

## Author

**Andrew Beekhof** <[andrew@beekhof.net](mailto:andrew@beekhof.net)>

: Author.