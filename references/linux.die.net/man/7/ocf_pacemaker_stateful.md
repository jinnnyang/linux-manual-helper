---
title: ocf_pacemaker_stateful(7) - Linux man page
source: "https://linux.die.net/man/7/ocf_pacemaker_stateful"
---

# ocf_pacemaker_stateful(7) - Linux man page

## Name

ocf_pacemaker_Stateful - Example stateful resource agent

## Synopsis

**OCF_RESKEY_state** =string

**Stateful** [start | stop | monitor | monitor | meta-data | validate-all]

## Description

This is an example resource agent that impliments two states

## Supported Parameters

**OCF_RESKEY_state** = string [/Stateful-{OCF_RESOURCE_INSTANCE}.state]

: 
  State file
  
  Location to store the resource state in

## Author

**Andrew Beekhof** <[andrew@beekhof.net](mailto:andrew@beekhof.net)>

: Author.