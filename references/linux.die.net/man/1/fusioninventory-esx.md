---
title: fusioninventory-esx(1) - Linux man page
source: "https://linux.die.net/man/1/fusioninventory-esx"
---

# fusioninventory-esx(1) - Linux man page

## Name

fusioninventory-esx - vCenter/ESX/ESXi remote inventory for FusionInventory or OCSInventory

## Synopsis

**fusioninventory-esx** [ *--host host --user user --password password --directory /tmp --tag tag* ]

## Examples

```
% fusioninventory-esx --host myesx --user foo --password bar --directory /tmp
```

You can import the .ocs file in your inventory server with the fusioninventory-injector tool. %fusioninventory-injector -v --file /tmp/*.ocs -u https://myserver/ocsinventory

## Description

*fusioninventory-esx* creates inventory of remote ESX/ESXi and vCenter VMware. It uses the SOAP interface of the remote server.

Supported systems:

*ESX and ESXi 3.5*
*ESX and ESXi 4.1*
*vCenter 4.1*
Active Directory users, please note the AD authentification don't work. You must create a account on the VMware server.

## Authors

This module has been written by TECLIB '.

The maintainer is Goneri LE BOUDER <[goneri@rulezlan.org](mailto:goneri@rulezlan.org)>

The FusionInventory project [fusioninventory-devel@lists.alioth.debian.org](mailto:fusioninventory-devel@lists.alioth.debian.org)

## Security

The SSL hostname check of the server is disabled.

## See Also

• FusionInventory website: <[http://www.FusionInventory.org/](http://www.fusioninventory.org/)>

• project Forge: <[http://Forge.FusionInventory.org](http://forge.fusioninventory.org)>

• The source code of the agent is available on:

• Gitorious: <[http://gitorious.org/fusioninventory](http://gitorious.org/fusioninventory)>

• Github: Lhttps://github.com/fusinv/fusioninventory-agent-task-esx>

• The mailing lists:

• <[http://lists.alioth.debian.org/mailman/listinfo/fusioninventory-devel](http://lists.alioth.debian.org/mailman/listinfo/fusioninventory-devel)>

• <[http://lists.alioth.debian.org/mailman/listinfo/fusioninventory-user](http://lists.alioth.debian.org/mailman/listinfo/fusioninventory-user)>

• IRC: #FusionInventory on FreeNode IRC Network

## Bugs

Please, use the mailing lists as much as possible. You can also use the bugtracker on [http://forge.fusionInventory.org](http://forge.fusioninventory.org/)

## Copyright

Copyright © 2011 FusionInventory project Copyright © 2011 TECLIB ' ( [http://www.teclib.com](http://www.teclib.com/) )

```
This program is free software; you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation; either version 2 of the License, or
(at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
GNU General Public License for more details.

You should have received a copy of the GNU General Public License
along with this program; if not, write to the Free Software
Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307 USA
```