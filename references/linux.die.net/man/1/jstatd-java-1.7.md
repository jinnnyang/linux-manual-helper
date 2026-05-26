---
title: jstatd-java-1.7.0-openjdk(1) - Linux man page
source: "https://linux.die.net/man/1/jstatd-java-1.7.0-openjdk"
---

# jstatd-java-1.7.0-openjdk(1) - Linux man page

## Name

jstatd - Virtual Machine jstat Daemon

## Synopsis

```
jstatd [  options  ]
```

## Parameters

options

: Command-line options. The options may be in any order. If there are redundant or contradictory options, the last option specified will take precedence.

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://res.oa.opera.com/i/2026/4/24/15022475284480.png) ![](https://t-odx.op-mobile.opera.com/billing?a=a13457996252416&adomain=amazon.co.jp&b=linux.die.net&bf=1&bl=1&cc=JP&ch=GOOGLE&cid=a13457996252416&clket=L3&cm=2&crid=m15022477322944&crm=13cfb65de7f1&ct=&dbbf=0.900&dbid=000e0dbfaa664e6aed80&dbt=1&dic=1&dm=GOOGLE&dpcid=axmjp-22&dpl=1&drid=000e0dbfaa664e6aed80&dvt=DESKTOP&ep=ep8314440202304&ext=sCb7zPfYhzumkO7N_Kj6_lKeobRcqrZ2ekPK2vxQZg6Kcteqv1Hxlh-XRN1u3lY1CSUK03sVAmB1u3urIKUsaCxwzWuTGsng4M1J4Abq9ZP3UpZ_v2e-Nx7Z9fU13m-lbXjOr4_tPvvtys_n0XeZxz42AM7dJNeMvEhSTWRP12cVoTjt4kzHi6bumLecRPMulVeYYNuxODxxkiUwMUFSTisSDFe7vsli2C2T9HYcrDP--QTRy3WsA336VcvZRrPZqOMcN9h3NapxunWYi46OgNtnnMFdZ37dRXInS1nOf6s%3D&extchk=456afa9e&iabCat=IAB22&impr_dl=1778501961901&iv=1&lang=en&m=m15022477322944&mbi=m20_f125&msz=336x280&od=1&ot=WINDOWS&ov=10&pic=1&pt=1&pubId=pub8314431288000&rb=Chrome&rbv=145.0.0.0&rf=1&rip=158.51.110.0&s=s9907021516928&sap=1&sc=3&schp=1-3&se=000e0dbfaa664e6aed80&siid=1&spid=166ebbe8b26bc4&srid=003af571-9a8a-4595-8dd3-bb283ebcacb8&ss=2&stid=624377385&tscid=c87cd0fa720c9cfe&u=5735b39a97ec85cd&urf=1&va=a13257978211968&vm=m13257978212160&ac=USD&ap=0.0104697645)![](https://tk.mosspf.net/adx/tracking?d=eyJkYXRlX3RpbWUiOiIyMDI2LTA1LTExIDE5OjE5OjIxIiwidGltZSI6MTc3ODQ5ODM2MSwicHVibGlzaGVyX2lkIjoyMDQyMiwiZm9ybWF0IjoyLCJwbF9pZF9pbnQiOjU1Mzg5NiwiYXBwX2lkX2ludCI6MTAzMzEyLCJwbF9pZCI6ImI2NmViYmZmNzY3ZjhiIiwiYXBwX2lkIjoiYTY2ZWJiZmQyN2IxYTYiLCJwbGF0Zm9ybSI6MSwicmVxdWVzdF9pZCI6Im9zc1Y0ajQ0MWwzcnA2V1dGNlhMZ1EiLCJvZmZlcl9maXJtX2lkIjo2NiwiYWR4X2FwaSI6MSwiYWR4X2FwaV9iaWRfZmxvb3IiOjAuMDA3NjQ5LCJ0cmFmZmljX3R5cGUiOjIsImNsaWVudF9pcCI6IjE1OC41MS4xMTAuMCIsImdlb19zaG9ydCI6IkpQIiwidWEiOiJNb3ppbGxhLzUuMCAoV2luZG93cyBOVCAxMC4wOyBXaW42NDsgeDY0KSBBcHBsZVdlYktpdC81MzcuMzYgKEtIVE1MLCBsaWtlIEdlY2tvKSBDaHJvbWUvMTQ1LjAuMC4wIFNhZmFyaS81MzcuMzYiLCJydGJfYWRfdHlwZSI6IjIiLCJydGJfcG9zIjoxLCJydGJfYWRfdHlwZV9zIjoiMiIsInJ0Yl9pbXBfc2l6ZSI6MSwiaXNfY3R2IjoyLCJkZXZpY2V0eXBlIjoyLCJsYW5ndWFnZSI6ImVuIiwiaXNwIjo3LCJjdXN0b21fcmVxdWVzdF9pZCI6IjAwM2FmNTcxLTlhOGEtNDU5NS04ZGQzLWJiMjgzZWJjYWNiOCIsInJ0Yl9yZXF1ZXN0X2lkIjoib3NzVjRqNDQxbDNycDZXV0Y2WExnUSIsIm1hc3Rlcl90eXBlIjoyLCJzY2hhaW5fY29tcGxldGUiOjEsInNjaGFpbl9hY3R1YWxfY291bnQiOjEsInNjaGFpbl9ub2RlMV9hc2kiOiJnb29nbGUuY29tIiwiZGlzcGxheW1hbmFnZXIiOiJHT09HTEUiLCJ0Y3IiOnsiZGVtYW5kX3BsX3J1bGVfaWQiOjYxOTd9LCJ2aWRlb190eXBlIjo5OSwiYmlkX3RzIjoxNzc4NDk4MzYxLCJzZXJ2ZXJfY2xvdWQiOiJsaW5vZGUiLCJzZXJ2ZXJfcmVnaW9uIjoic2ciLCJ0cmFmZmljX3R5cGVfc2l0ZSI6MiwiY29uc2VudF90eXBlIjoiMiIsImRzcF9pZCI6NTIsImJpZF9pZCI6IjAwMGUwZGJmYWE2NjRlNmFlZDgwIiwib2lkIjoiNTJfMl9jcl9tMTUwMjI0NzczMjI5NDQiLCJjX2lkIjoibTE1MDIyNDc3MzIyOTQ0IiwidmVyIjoib3V0U2VhQXBpIiwiZHNwX2N1cnJlbmN5IjoiVVNEIiwiY3VycmVuY3lfcmF0ZSI6MSwicmV2ZW51ZV9jdXRfcmF0ZSI6MC4xNSwicGtnIjoiYW1hem9uLmNvLmpwIiwiYWRvbWFpbiI6ImFtYXpvbi5jby5qcCIsIm9yaWdpbmFsX3ByaWNlX3N0ciI6Imw3VTNXWmd0eVFCWFU2VmE3SG82b2VoUmtFa3FOZ3A3Zy1UTndGSzNVS3M9IiwiZGlzY291bnRfdXNkX3ByaWNlX3N0ciI6IlJ4SWVwejNmdlJyWUxrSzJZcXBUbU5WNjJ3dVpkZjVVajkxajlwZVdZdVk9IiwiZHNwX3BsYWNlbWVudCI6IjYyNDM3NzM4NSIsInF1ZXJ5X3RpbWUiOjI2MywidG1heCI6MzIwLCJibGFja19hZF90eXBlIjoiOSIsIlR5cGUiOiJhZHhJbXAiLCJleHBpcmUiOjE4MCwiY2FtcGFpZ25faWQiOiJhMTM0NTc5OTYyNTI0MTYiLCJiaWRmbG9vciI6MC4wMDg5OTg4MjM1Mjk0MTE3NjYsImRzcF9yZXFfd19oIjoiMzM2KjI4MCIsImRzcF9yZXNfd19oIjoiMzM2KjI4MCIsImZsb3dfd19oIjoiMzM2KjI4MCIsImh0dHBfc3RhdHVzX2NvZGUiOjIwMCwiZmxvd192YXJfd19oIjoiMCowIiwidXNkX2NueSI6Ni44MDA1fQ==&auction_price=agG7OQAHNRwINBYgACtuq7uFl0hvUvOL-Wx9hg&pixalate_mark=0&doubleverify_mark=0)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSYykWy3XhHZHORsQ4l5IjuWRlTwW8Y6TrrC29tThX6uJcEZIQ7GC_Ru4DWUz2ApG4SkNmQOOhdFGpRA3bXnPGhO1Bv0w)

The **jstatd** tool is an RMI server application that monitors for the creation and termination of instrumented HotSpot Java virtual machines (JVMs) and provides a interface to allow remote monitoring tools to attach to JVMs running on the local host.

The **jstatd** server requires the presence of an RMI registry on the local host. The **jstatd** server will attempt to attach to the RMI registry on the default port, or on the port indicated by the *-p port* option. If an RMI registry is not found, one will be created within the **jstatd** application bound to the port indicated by the *-p port* option or to the default RMI registry port if *-p port* is omitted. Creation of an internal RMI registry can be inhibited by specifying the *-nr* option.

**NOTE:** This utility is unsupported and may or may not be available in future versions of the JDK. It is not currently available on the Windows 98 and Windows ME platforms.

## Options

The **jstatd** command supports the following options:

-nr
: Do not attempt to create an internal RMI registry within the *jstatd* process when an existing RMI registry is not found.

-p port
: Port number where the RMI registry is expected to be found, or, if not found, created if *-nr* is not specified.

-n rminame
: Name to which the remote RMI object is bound in the RMI registry. The default name is *JStatRemoteHost* . If multiple **jstatd** servers are started on the same host, the name of the exported RMI object for each server can be made unique by specifying this option. However, doing so will require that the unique server name be included in the monitoring client's *hostid* and *vmid* strings.

-Joption
: Pass *option* to the **java** launcher called by **javac** . For example, **-J-Xms48m** sets the startup memory to 48 megabytes. It is a common convention for **-J** to pass options to the underlying VM executing applications written in Java.

## Security

The **jstatd** server can only monitor JVMs for which it has the appropriate native access permissions. Therefor the **jstatd** process must be running with the same user credentials as the target JVMs. Some user credentials, such as the *root* user in UNIX(TM) based systems, have permission to access the instrumentation exported by any JVM on the system. A **jstatd** process running with such credentials can monitor any JVM on the system, but introduces additional security concerns.

The **jstatd** server does not provide any authentication of remote clients. Therefore, running a **jstatd** server process exposes the instrumentation export by all JVMs for which the **jstatd** process has access permissions to any user on the network. This exposure may be undesireable in your environment and local security policies should be considered before starting the **jstatd** process, particularly in production environments or on unsecure networks.

The **jstatd** server installs an instance of RMISecurityPolicy if no other security manager has been installed and therefore requires a security policy file to be specified. The policy file must conform to the default policy implementation's *Policy File Syntax* @  
[http://docs.oracle.com/javase/7/docs/technotes/guides/security/PolicyFiles.html](http://docs.oracle.com/javase/7/docs/technotes/guides/security/PolicyFiles.html).

The following policy file will allow the **jstatd** server to run without any security exceptions. This policy is less liberal then granting all permissions to all codebases, but is more liberal than a policy that grants the minimal permissions to run the **jstatd** server.

```
grant codebase "file:${java.home}/../lib/tools.jar" {

  permission java.security.AllPermission;

};
```

To use this policy, copy the text into a file called *jstatd.all.policy* and run the **jstatd** server as follows:

```
jstatd -J-Djava.security.policy=jstatd.all.policy
```

For sites with more restrictive security practices, it is possible to use a custom policy file to limit access to specific trusted hosts or networks, though such techniques are subject to IP addreess spoofing attacks. If your security concerns cannot be addressed with a customized policy file, then the safest action is to not run the **jstatd** server and use the **jstat** and **jps** tools locally.

## Remote Interface

The interface exported by the **jstatd** process is proprietary and is guaranteed to change. Users and developers are discouraged from writing to this interface.

## Examples

Here are some examples of starting **jstatd** . Note that the **jstatd** scripts automatically start the server in the background.

**Using Internal RMI Registry**

This example demonstrates starting **jstatd** with an internal RMI registry. This example assumes that no other server is bound to the default RMI Registry port (port 1099).

```
jstatd -J-Djava.security.policy=all.policy
```

**Using External RMI Registry**

This example demonstrates starting **jstatd** with a external RMI registry.

```
rmiregistry&
jstatd -J-Djava.security.policy=all.policy
```

This example demonstrates starting **jstatd** with an external RMI registry server on port 2020.

```
rmiregistry 2020&
jstatd -J-Djava.security.policy=all.policy -p 2020
```

This example demonstrates starting **jstatd** with an external RMI registry on port 2020, bound to name AlternateJstatdServerName.

```
rmiregistry 2020&
jstatd -J-Djava.security.policy=all.policy -p 2020 -n AlternateJstatdServerName
```

**Inhibiting creation of an in-process RMI registry**

This example demonstrates starting **jstatd** such that it will not create a RMI registry if one is not found. This example assumes an RMI registry is already running. If it is not, an appropriate error message is emitted.

```
jstatd -J-Djava.security.policy=all.policy -nr
```

**Enabling RMI logging capabilities.**

This example demonstrates starting **jstatd** with RMI logging capabilities enabled. This technique is useful as a troubleshooting aid or for monitoring server activities.

```
jstatd -J-Djava.security.policy=all.policy -J-Djava.rmi.server.logCalls=true
```

## See Also

: 
  o
  
  **java** (1) - the Java Application Launcher
  
  o
  
  **jps** (1) - the Java Process Status Application
  
  o
  
  **jstat** (1) - the Java Virtual Machine Statistics Monitoring Tool
  
  o
  
  *rmiregistry* @
: [http://docs.oracle.com/javase/7/docs/technotes/tools/index.html#rmi](http://docs.oracle.com/javase/7/docs/technotes/tools/index.html#rmi) - the Java Remote Object Registry