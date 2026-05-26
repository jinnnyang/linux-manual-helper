---
title: wicd-wired-settings.conf(5) - Linux man page
source: "https://linux.die.net/man/5/wicd-wired-settings.conf"
---

# wicd-wired-settings.conf(5) - Linux man page

## Name

wicd-wired-settings.conf - controls Wicd's wired network settings

## Description

This file contains configuration information for wired interfaces in Wicd.

This file is located at /etc/dhcp/wired-settings.conf

## Settings

**default =** *<0|1>*
: This option decides whether to use this profile as the default. 0 = do not use this profile as default.  
  1 = use this profile as default.

**beforescript =** *<None|arbitrary_script>*
: This defines a script to run before Wicd brings up the connection. The script should be a Bourne-compatible script and should be executable.  
  IMPORTANT - scripts should ONLY be writable by root and located in a directory that is only writable by root.

**afterscript =** *<None|arbitrary_script>*
: This defines a script to run after Wicd brings up the connection. The script should be a Bourne-compatible script and should be executable.  
  IMPORTANT - scripts should ONLY be writable by root and located in a directory that is only writable by root.

**predisconnectscript =** *<None|arbitrary_script>*
: This defines a script to run before Wicd disconnects the interface. The script should be a Bourne-compatible script and should be executable.

**postdisconnectscript =** *<None|arbitrary_script>*
: This defines a script to run after Wicd disconnects the interface. The script should be a Bourne-compatible script and should be executable.  
  IMPORTANT - scripts should ONLY be writable by root and located in a directory that is only writable by root.

**ip =** *<None|ip_address>*
: Use this option if you have a static ip address for your system.

**netmask =** *<None|network* **mask>**
: This setting is only appropriate if a static ip address is configured above.

**broadcast =** *<None|broadcast_address>*
: This setting is only appropriate if a static ip address is configured above.

**gateway =** *<None|gateway_address>*
: This setting is only appropriate if a static ip address is configured above.

**use_static_dns =** *<True|False>*
: True = use static DNS servers instead of accepting what the dhcp server supplies.

**use_global_dns =** *<True|False>*
: True = use the global DNS servers provided in ***[wicd-manager-settings.conf](https://linux.die.net/man/5/wicd-manager-settings.conf)** (5)* . This option is only appropriate if "use_static_dns = True"

**dns1 =** *<None|ip_address>*
: Static DNS address if "use_static_dns = True" and "use_global_dns = False"

**dns2 =** *<None|ip_address>*
: Static DNS address if "use_static_dns = True" and "use_global_dns = False"

**dns3 =** *<None|ip_address>*
: Static DNS address if "use_static_dns = True" and "use_global_dns = False"

## See Also

***[wicd](https://linux.die.net/man/8/wicd)** (8)* , ***[wicd-curses](https://linux.die.net/man/8/wicd-curses)** (8)* , ***[wicd-manager-settings.conf](https://linux.die.net/man/5/wicd-manager-settings.conf)** (5)* , ***[wicd-wireless-settings.conf](https://linux.die.net/man/5/wicd-wireless-settings.conf)** (5)* .