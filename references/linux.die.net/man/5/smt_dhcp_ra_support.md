---
title: smt_dhcp_ra_support.conf(5) - Linux man page
source: "https://linux.die.net/man/5/smt_dhcp_ra_support.conf"
---

# smt_dhcp_ra_support.conf(5) - Linux man page

## Name

smt_dhcp_ra_support.conf - The configuration file for the DHCP Management using WBEM technologies.

## Synopsis

The **smt_dhcp_ra_support.conf** file is used to configure the WBEM-SMT instrumentation components. It defines several configuration parameters that are required to run the CMPI provider correctly.

## Description

This configuration file is used to define some variables used for the WBEM-SMT DHCP Instrumentation. The providers will pick up the values from this file and process according to these settings.

## File Format

The file is used in the ini-style format. Which means to set a configuration parameter you have to specify a name value pair like

*<name>* = *<value>*

where **name** is a known configuration parameter and **value** a valid value for the configuration parameter.

Is a line starting with **#** then the line is used as a comment. Empty lines are totally ignored from any processing.

## Error Handling

If an attribute name is not known, it will be ignored from any further processing.  
Misspelled values or values which are exceeding the values ranges will automatically be replaced by the attributes default value.

## Configuration Parameters

dhcpconf
: The dhcpconf attribute is used to define the location and the name of the DHCP configuration file.  
  The default is *'/etc/dhcpd.conf'*

initscript
: The initscript attribute defines the location and the name of the init script which is used to start/stop/restart the DHCP server.  
  The default is *'/etc/rc.d/init.d/dhcpd'*

scriptdir
: The scriptdir attribute is used to define the directory where several scripts are located. These are used by the resource access layer.  
  The default is *'/usr/share/sblim-cmpi-dhcp'*

## Author

The initial man page has been written by Wolfgang Taphorn <[taphorn@de.ibm.com](mailto:taphorn@de.ibm.com)>

To report weird behavior and bugs or suggestions and help contact the sblim project by sending email to the sblim-devel mailing list at [sblim-devel@lists.sourceforge.net](mailto:sblim-devel@lists.sourceforge.net).