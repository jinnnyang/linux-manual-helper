---
title: saml_assertion_init(1) - Linux man page
source: "https://linux.die.net/man/1/saml_assertion_init"
---

# saml_assertion_init(1) - Linux man page

## Name

saml_assertion_init - ARC client to voms saml service, or arc aa

service

## Description

The **saml_assertion_init** command is a prototype client which is used for sending an attribute query request to a voms saml service or arc aa service.

## Synopsis

**saml_assertion_init [options] [filename ...]**

saml_assertion_init -c saml_assertion_init_client.xml -d DEBUG [https://squark.uio.no:8443/voms/saml/knowarc/services/AttributeAuthorityPortType](https://squark.uio.no:8443/voms/saml/knowarc/services/AttributeAuthorityPortType)

## Options

**-c** [-] *configurefile* , **-conf** [-] *configurefile*
: specify the configuration file of this client

**-d** *debuglevel* , **-debug** *debuglevel*
: FATAL, ERROR, WARNING, INFO, VERBOSE or DEBUG

**-v** , **-version**
: print version information

**-?** , **-help**
: print help

## Arguments

**serviceurl** ...
: url to saml aa service

## Extended Description

The **saml_assertion_init** command is a prototype client which is used for sending an attribute query request to a saml aa service.

*Examples* :

**saml_assertion_init -c saml_assertion_init_client.xml -d DEBUG [https://squark.uio.no:8443/voms/saml/knowarc/services/AttributeAuthorityPortType](https://squark.uio.no:8443/voms/saml/knowarc/services/AttributeAuthorityPortType)** ...
: send the attribute query request to [https://squark.uio.no:8443/voms/saml/knowarc/services/AttributeAuthorityPortType](https://squark.uio.no:8443/voms/saml/knowarc/services/AttributeAuthorityPortType)

## Files

- **..**
- Some options can be given default values by specifying them in the ARC configuration file.

## Environment Variables

**ARC_LOCATION**
: The location where ARC is installed can be specified by this variable. If not specified the install location will be determined from the path to the command being executed, and if this fails a WARNING will be given stating the location which will be used.

**ARC_PLUGIN_PATH**
: The location of ARC plugins can be specified by this variable. Multiple locations can be specified by separating them by : (; in Windows). The default location is **$ARC_LOCATION** /lib/arc (\ in Windows).

## Copyright

APACHE LICENSE Version 2.0

## Author

Weizhong Qiang <[weizhong.qiang@fys.uio.no](mailto:weizhong.qiang@fys.uio.no)>