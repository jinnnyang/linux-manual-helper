---
title: ocf_pacemaker_dummy(7) - Linux man page
source: "https://linux.die.net/man/7/ocf_pacemaker_dummy"
---

# ocf_pacemaker_dummy(7) - Linux man page

## Name

ocf_pacemaker_Dummy - Example stateless resource agent

## Synopsis

**OCF_RESKEY_state** =string [ **OCF_RESKEY_fake** =string] **OCF_RESKEY_op_sleep** =string

**Dummy** [start | stop | monitor | reload | migrate_to | migrate_from | validate-all | meta-data]

## Description

This is a Dummy Resource Agent. It does absolutely nothing except keep track of whether its running or not. Its purpose in life is for testing and to serve as a template for RA writers. NB: Please pay attention to the timeouts specified in the actions section below. They should be meaningful for the kind of resource the agent manages. They should be the minimum advised timeouts, but they shouldn't/cannot cover _all_ possible resource instances. So, try to be neither overly generous nor too stingy, but moderate. The minimum timeouts should never be below 10 seconds.

## Supported Parameters

**OCF_RESKEY_state** = string [/Dummy-{OCF_RESOURCE_INSTANCE}.state]

: 
  State file
  
  Location to store the resource state in.

**OCF_RESKEY_fake** = string [dummy]
: 
  Fake attribute that can be changed to cause a reload
  
  Fake attribute that can be changed to cause a reload

**OCF_RESKEY_op_sleep** = string [0]
: 
  Operation sleep duration in seconds.
  
  Number of seconds to sleep during operations. This can be used to test how the cluster reacts to operation timeouts.

## Author

**Andrew Beekhof** <[andrew@beekhof.net](mailto:andrew@beekhof.net)>

: Author.