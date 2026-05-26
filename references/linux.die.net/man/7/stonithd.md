---
title: stonithd(7) - Linux man page
source: "https://linux.die.net/man/7/stonithd"
---

# stonithd(7) - Linux man page

## Name

stonithd - Options available for all stonith resources

## Synopsis

[ **stonith-timeout** =time] [ **priority** =integer] [ **pcmk_host_argument** =string] [ **pcmk_host_map** =string] [ **pcmk_host_list** =string] [ **pcmk_host_check** =string] [ **pcmk_reboot_action** =string] [ **pcmk_reboot_retries** =integer] [ **pcmk_off_action** =string] [ **pcmk_off_retries** =integer] [ **pcmk_list_action** =string] [ **pcmk_list_retries** =integer] [ **pcmk_monitor_action** =string] [ **pcmk_monitor_retries** =integer] [ **pcmk_status_action** =string] [ **pcmk_status_retries** =integer]

## Description

This is a fake resource that details the instance attributes handled by stonithd.

## Supported Parameters

**stonith-timeout** = time [60s]

: 
  How long to wait for the STONITH action to complete per a stonith device.
  
  Overrides the stonith-timeout cluster property

**priority** = integer [0]
: The priority of the stonith resource. The lower the number, the higher the priority.

**pcmk_host_argument** = string [port]
: 
  Advanced use only: An alternate parameter to supply instead of 'port'
  
  Some devices do not support the standard 'port' parameter or may provide additional ones. Use this to specify an alternate, device-specific, parameter that should indicate the machine to be fenced. A value of 'none' can be used to tell the cluster not to supply any additional parameters.

**pcmk_host_map** = string []
: 
  A mapping of host names to ports numbers for devices that do not support host names.
  
  Eg. node1:1;node2:2,3 would tell the cluster to use port 1 for node1 and ports 2 and 3 for node2

**pcmk_host_list** = string []
: A list of machines controlled by this device (Optional unless pcmk_host_check=static-list).

**pcmk_host_check** = string [dynamic-list]
: 
  How to determin which machines are controlled by the device.
  
  Allowed values: dynamic-list (query the device), static-list (check the pcmk_host_list attribute), none (assume every device can fence every machine)

**pcmk_reboot_action** = string [reboot]
: 
  Advanced use only: An alternate command to run instead of 'reboot'
  
  Some devices do not support the standard commands or may provide additional ones. Use this to specify an alternate, device-specific, command that implements the 'reboot' action.

**pcmk_reboot_retries** = integer [2]
: 
  Advanced use only: The maximum number of times to retry the 'reboot' command within the timeout period
  
  Some devices do not support multiple connections. Operations may 'fail' if the device is busy with another task so Pacemaker will automatically retry the operation, if there is time remaining. Use this option to alter the number of times Pacemaker retries 'reboot' actions before giving up.

**pcmk_off_action** = string [off]
: 
  Advanced use only: An alternate command to run instead of 'off'
  
  Some devices do not support the standard commands or may provide additional ones. Use this to specify an alternate, device-specific, command that implements the 'off' action.

**pcmk_off_retries** = integer [2]
: 
  Advanced use only: The maximum number of times to retry the 'off' command within the timeout period
  
  Some devices do not support multiple connections. Operations may 'fail' if the device is busy with another task so Pacemaker will automatically retry the operation, if there is time remaining. Use this option to alter the number of times Pacemaker retries 'off' actions before giving up.

**pcmk_list_action** = string [list]
: 
  Advanced use only: An alternate command to run instead of 'list'
  
  Some devices do not support the standard commands or may provide additional ones. Use this to specify an alternate, device-specific, command that implements the 'list' action.

**pcmk_list_retries** = integer [2]
: 
  Advanced use only: The maximum number of times to retry the 'list' command within the timeout period
  
  Some devices do not support multiple connections. Operations may 'fail' if the device is busy with another task so Pacemaker will automatically retry the operation, if there is time remaining. Use this option to alter the number of times Pacemaker retries 'list' actions before giving up.

**pcmk_monitor_action** = string [monitor]
: 
  Advanced use only: An alternate command to run instead of 'monitor'
  
  Some devices do not support the standard commands or may provide additional ones. Use this to specify an alternate, device-specific, command that implements the 'monitor' action.

**pcmk_monitor_retries** = integer [2]
: 
  Advanced use only: The maximum number of times to retry the 'monitor' command within the timeout period
  
  Some devices do not support multiple connections. Operations may 'fail' if the device is busy with another task so Pacemaker will automatically retry the operation, if there is time remaining. Use this option to alter the number of times Pacemaker retries 'monitor' actions before giving up.

**pcmk_status_action** = string [status]
: 
  Advanced use only: An alternate command to run instead of 'status'
  
  Some devices do not support the standard commands or may provide additional ones. Use this to specify an alternate, device-specific, command that implements the 'status' action.

**pcmk_status_retries** = integer [2]
: 
  Advanced use only: The maximum number of times to retry the 'status' command within the timeout period
  
  Some devices do not support multiple connections. Operations may 'fail' if the device is busy with another task so Pacemaker will automatically retry the operation, if there is time remaining. Use this option to alter the number of times Pacemaker retries 'status' actions before giving up.

## Author

**Andrew Beekhof** <[andrew@beekhof.net](mailto:andrew@beekhof.net)>

: Author.