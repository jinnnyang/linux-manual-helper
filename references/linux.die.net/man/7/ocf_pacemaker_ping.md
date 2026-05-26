---
title: "ocf_pacemaker_ping(7): node connectivity - Linux man page"
source: "https://linux.die.net/man/7/ocf_pacemaker_ping"
---

# ocf_pacemaker_ping(7) - Linux man page

## Name

ocf_pacemaker_ping - node connectivity

## Synopsis

[ **OCF_RESKEY_pidfile** =string] [ **OCF_RESKEY_dampen** =integer] [ **OCF_RESKEY_name** =string] [ **OCF_RESKEY_multiplier** =integer] [ **OCF_RESKEY_host_list** =string] [ **OCF_RESKEY_attempts** =integer] [ **OCF_RESKEY_timeout** =integer] [ **OCF_RESKEY_options** =string] [ **OCF_RESKEY_debug** =string]

**ping** [start | stop | reload | monitor | meta-data | validate-all]

## Description

Every time the monitor action is run, this resource agent records (in the CIB) the current number of ping nodes the host can connect to. It is essentially the same as pingd except that it uses the system ping tool to obtain the results.

## Supported Parameters

**OCF_RESKEY_pidfile** = string [/ping-]

: PID file

**OCF_RESKEY_dampen** = integer [5s]
: 
  Dampening interval
  
  The time to wait (dampening) further changes occur

**OCF_RESKEY_name** = string [pingd]
: 
  Attribute name
  
  The name of the attributes to set. This is the name to be used in the constraints.

**OCF_RESKEY_multiplier** = integer []
: 
  Value multiplier
  
  The number by which to multiply the number of connected ping nodes by

**OCF_RESKEY_host_list** = string []
: 
  Host list
  
  The list of ping nodes to count.

**OCF_RESKEY_attempts** = integer [2]
: 
  no. of ping attempts
  
  Number of ping attempts, per host, before declaring it dead

**OCF_RESKEY_timeout** = integer [2]
: 
  ping timeout in seconds
  
  How long, in seconds, to wait before declaring a ping lost

**OCF_RESKEY_options** = string []
: 
  Extra Options
  
  A catch all for any other options that need to be passed to ping.

**OCF_RESKEY_debug** = string [false]
: 
  Verbose logging
  
  Enables to use default attrd_updater verbose logging on every call.

## Author

**Andrew Beekhof** <[andrew@beekhof.net](mailto:andrew@beekhof.net)>

: Author.