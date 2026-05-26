---
title: ocf_pacemaker_healthcpu(7) - Linux man page
source: "https://linux.die.net/man/7/ocf_pacemaker_healthcpu"
---

# ocf_pacemaker_healthcpu(7) - Linux man page

## Name

ocf_pacemaker_HealthCPU - System health CPU usage

## Synopsis

**OCF_RESKEY_state** =string **OCF_RESKEY_yellow_limit** =string **OCF_RESKEY_red_limit** =string

**HealthCPU** [start | stop | monitor | meta-data | validate-all]

## Description

Systhem health agent that measures the CPU idling and updates the #health-cpu attribute.

## Supported Parameters

**OCF_RESKEY_state** = string [/health-cpu-{OCF_RESOURCE_INSTANCE}.state]

: 
  State file
  
  Location to store the resource state in.

**OCF_RESKEY_yellow_limit** = string [50]
: 
  Lower limit for yellow health attribute
  
  Lower (!) limit of idle percentage to switch the health attribute to yellow. I.e. the #health-cpu will go yellow if the %idle of the CPU falls below 50%.

**OCF_RESKEY_red_limit** = string [10]
: 
  Lower limit for red health attribute
  
  Lower (!) limit of idle percentage to switch the health attribute to red. I.e. the #health-cpu will go red if the %idle of the CPU falls below 10%.

## Author

**Andrew Beekhof** <[andrew@beekhof.net](mailto:andrew@beekhof.net)>

: Author.