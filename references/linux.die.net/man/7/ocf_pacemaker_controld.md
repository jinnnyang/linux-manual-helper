---
title: "ocf_pacemaker_controld(7): DLM Agent for OCFS2 - Linux man page"
source: "https://linux.die.net/man/7/ocf_pacemaker_controld"
---

# ocf_pacemaker_controld(7) - Linux man page

## Name

ocf_pacemaker_controld - DLM Agent for OCFS2

## Synopsis

**OCF_RESKEY_args** =string **OCF_RESKEY_configdir** =string **OCF_RESKEY_daemon** =string

**controld** [start | stop | monitor | meta-data | validate-all]

## Description

This Resource Agent can control the dlm_controld services needed by ocfs2. It assumes that dlm_controld is in your default PATH. In most cases, it should be run as an anonymous clone.

## Supported Parameters

**OCF_RESKEY_args** = string [-q 0]

: 
  DLM Options
  
  Any additional options to start the dlm_controld service with

**OCF_RESKEY_configdir** = string [/sys/kernel/config]
: 
  Location of configfs
  
  The location where configfs is or should be mounted

**OCF_RESKEY_daemon** = string [dlm_controld.pcmk]
: 
  The daemon to start
  
  The daemon to start - supports gfs_controld(.pcmk) and dlm_controld(.pcmk)

## Author

**Andrew Beekhof** <[andrew@beekhof.net](mailto:andrew@beekhof.net)>

: Author.