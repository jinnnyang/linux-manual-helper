---
title: "iscsi.conf(5): iSCSI Driver config - Linux man page"
source: "https://linux.die.net/man/5/iscsi.conf"
---

# iscsi.conf(5) - Linux man page

## Name

iscsi.conf - iSCSI Driver Configuration

## Synopsis

**/etc/iscsi.conf**

## Description

This manual page describes the format of /etc/iscsi.conf file. This file is a simple text file that 'iscsid' uses to locate iSCSI targets and configure various operational parameters. Comments are marked by lines beginning with '#'. The conf file can have entries related to following categories:

A) Target Discovery via 'SendTargets' mechanism.  
B) Target Discovery via SLP mechanism.  
C) Authentication settings.  
D) Digest settings.  
E) Connection timeouts.  
F) Session timeouts.  
G) Error handling timeouts.  
H) iSCSI Operational Parameters.  
I) TCP settings.  
J) Per Target settings  
K) Per Subnet settings.  
L) Enable/Disable Targets or portals.  
M) Keeping Discovery Session Alive

## Options of Category A:

**DiscoveryAddress=<address>** IP address or hostname to use for target discovery. A TCP port number may be specified by appending a colon followed by the port number. This entry must start in the first column, and must not contain any whitespace. **TargetIpAddr=<address>** A synonym for DiscoveryAddress.

## Options of Category B:

**SLPMulticast=all|none|IP1,IP2,...** Specify the usage of SLP discovery mechanism for target discovery using Multicast. Valid options are :

**all**
: Use all network interfaces on the host machine to multicast SLP queries.

**none**
: Do not use SLP multicast.

**list of IP address**
: specify a list of IP addresses on the host machine to be used to multicast SLP queries. **SLPUnicast=<address>** Specify the IP address to which SLP queries for discovering targets can be unicasted. **PollInterval=<time>** Specify the interval between successive SLP queries. An interval of zero means the query should be sent only once. If no value is specified, a default time of 300 seconds will be used. The time value can be specified as either **300s** for seconds or **5m** for minutes or **1h** for hours.

## Options of Category C:

**IncomingUsername=<user>** Specify the CHAP authentication user name that should be received from target during authentication of target by initiator. **IncomingPassword=<pass>** Specify the CHAP authentication password that should be received from target during authentication of target by initiator. **OutgoingUsername=<user>** Specify the CHAP authentication user name that should be sent by initiator during authentication of initiator by target. **OutgoingPassword=<pass>** Specify the CHAP authentication password that should be sent by initiator during authentication of initiator by target. **Username=<user>** Synonym for OutgoingUsername. **Password=<pass>** Synonym for OutgoingPassword.

## Note:

IncomingPassword has to be different from OutgoingPassword. It is possible to have initiator authentication alone, both initiator and target authentication but not target authentication alone.

The maximum length for the incoming or outgoing password or username is 256 characters.

## Options of Category D:

**HeaderDigest=always|never|prefer-on|prefer-off**

Specify how to negotiate the use of CRC32C checks to detect the corruption of iSCSI PDU header and data. The available options are:

**always**
: require digests, and fail to login if the target requires no digests.

**never**
: require no digests, and fail to login if the target requires digests.

**prefer-on**
: prefer digests, but login with no digests if the target refuses to use digests.

**prefer-off**
: prefer no digests, but login with digests if the target insists on using them.

## Note:

If the HeaderDigest option is not specified in the conf file then a default value of 'prefer-off' is taken by the driver.

## Options of Category E:

**LoginTimeout=<secs>** Specify the time in seconds to wait for a login PDU to be sent or received before failing the login on a particular connection. If this entry is not present in the conf file, a default value of 15 secs is taken by driver.

The below mentioned timeouts, IdleTimeout and ActiveTimeout determine when a ping has to be sent so as to determine the status of the connection. 'ping' will be sent only if there is no inbound traffic from target even after the timeout. **IdleTimeout=<secs>** Specify the time in secs. This timeout will be used if there are no active tasks in the session. If this entry is not present in the conf file, a default value of 60 seconds is taken by the driver. **ActiveTimeout=<secs>** Specify the time in secs. This timeout will be used if there are active tasks in the session. If this entry is not present in the conf file, a default value of 5 seconds is taken by the driver. **PingTimeout=<secs>** Specify the time in seconds to wait for a ping response before declaring the session as dead and attempting a re-establishment. If this entry is not present in the conf file, a default value of 5 seconds is taken by the driver.

## Options of Category F:

The session timeout settings in iSCSI driver are tuned to maintain data integrity under non ideal conditions. This value can be tuned based on the type of situation. Refer README for description of timeout settings and recommended timeout settings under different situations. **ConnFailTimeout=<secs>** Specify the time in seconds to wait for a session re-establishment. If a session is not re-established in 'ConnFailTimeout' seconds then I/Os on the session will be failed immediately without honoring the timeout associated with the SCSI command. By default the timeout value is 0 which means no timeout.

## Options of Category G:

**AbortTimeout=<secs>** Specify the time in seconds to wait for an abort to complete before declaring the abort as failed. If an entry is not specified in the conf file, then a default value of 10 seconds is taken by driver. **ResetTimeout=<secs>** Specify the time in seconds to wait for a reset to complete before declaring the reset as failed. If an entry is not specified in the conf file, then a default value of 30 seconds is taken by driver.

## Options of Category H:

The default values of these settings have already been tuned for optimal performance in iSCSI driver. Hence these should not be normally modified. **InitialR2T=yes|no** Specify the initiator's preference for InitialR2T text key. Valid options are:

**yes**
: initiator must wait for an R2T before transmitting data.

**no**
: initiator has an implied Initial R2T for 'FirstBurstLength' at offset 0. If not specified in conf file, a default value of 'no' is assumed. **ImmediateData=yes|no** Specify the initiator's preference for ImmediateData text key. Valid options are:

**yes**
: initiator sends unsolicited data with the iSCSI command PDU. If not specified in conf file, a default value of 'yes' is assumed.

**no**
: initiator does not send unsolicited data with the iSCSI command PDU **MaxRecvDataSegmentLength=<bytes>** Specify the maximum no of bytes, initiator can receive in the data segment of an iSCSI PDU. The value specified must be in the range <512 to (2^24 -1)>. If not specified in the conf file, a default value of 128 kb is assumed. **FirstBurstLength=<bytes>** Specify the number of bytes of unsolicited data, the initiator can send. The value specified must be in the range <512 to (2^24 - 1)>. If not specified in the conf file, a default value of 256 kb is assumed. **MaxBurstLength=<bytes>** Specify the maximum SCSI payload that the initiator can receive/send in a Data-In or a solicited Data-Out iSCSI sequence. The value specified must be in the range <512 to (2^24-1)>. If not specified in the conf file, a default value of (16 * 1024 * 1024) - 1024 is taken.

## Options of Category I:

**TCPWindowSize=<number>** Specify the TCP Window size to be set for the TCP socket used for iSCSI connection. If not specified in the conf file, a default value of 256 kb is taken.

## Note:

- Configuration entries of category C to category I and category L,M can be global across all target connections.  
- Entries of category D to H and category L can be specified for a particular target.  
- Entries of category E,G,I can be specified per subnet.  
- Entries of category C,E and M can be specified per DiscoveryAddress.  
- Entries of category C can be specifed per SLP entry(SLPMulticast or SLPUnicast).  
- The parameters are global if they appear before any DiscoveryAddress or TargetName or Subnet or SLP entries. The global entries need to start at column 1.  
- Entries of category C under DiscoveryAddress are applicable to all targets discovered on this address.  
- Entries of category E and M under DiscoveryAddress are applicable only to the DiscoverySession.  
- Entries that appear below a 'TargetName' entry apply for that particular target.  
- If they appear below a 'Subnet' entry then they apply for sessions using that portals that fall into the subnet.  
- Entries of category C under SLP entries are applicable for targets discovered through SLP on the interfaces mentioned.  
- Settings which are specific to a 'DiscoveryAddress' or 'TargetName' or 'Subnet' or 'SLP' entry should NOT start at column 1 i.e., they have to be indented by atlease one whitespace character.

The formats for TargetName and subnet entries are given below.

## Options of Category J:

**TargetName=<name>** <name> is iSCSI Target name in iqn or eui format. Target specific settings should be entered below the respective TargetName entry. These target-specific settings will be applicable for all iSCSI sessions to the target.

## Options of Category K:

**Subnet=<subnet address>** Subnet settings apply to sessions to a network portal in one of the specified subnets, or whose address matches one of the specified addresses. Subnet takes the "address" and "netmask" values in the format specified below. Subnet=10.4.100.0/24 **Address=<a.b.c.d>** Address is a shorthand to Subnet values with a netmask of 32. Example: Address=10.4.100.0

## Options of Category L:

**Enabled=yes|no** The above parameter can be used to globally enable or disable targets or to selectively enable targets or portals under the Targetname or Address/Subnet option. Valid options are:

**yes**
: TargetNames or portals mentioned after this line will be enabled by default

**no**
: 
  TargetNames portals mentioned after this
  
  line will be disabled by default

## Options of Category M:

**Continuous=yes|no** Specify whether discovery session should be kept alive or not after doing the discovery. Valid options are:

**yes**
: iSCSI initiator waits for IdleTimeout(60 seconds, default) to get a NOP-IN from target. If initiator gets a NOP-IN from target during IdleTimeout then initiator replies with NOP-OUT. But if initiator does not get a NOP-IN from target during Idletimeout then it sends NOP-OUT and expects NOP-IN response from target within PingTimeout(5 seconds, default). If target does not respond within PingTimeout then initiator assumes the connection has been inadvertently broken, drops the current discovery session and attempts to establish a new discovery session.

**no**
: iSCSI initiator closes the connection and will not attempt to establish a new one. **SendAsyncText=yes|no** Specify whether async event notification needs to be sent by the target. Valid options are:

**yes**
: Target sends vendor specific async messages when target configuration changes. The events can be target becoming available or unavailable, portal being added or removed.

**no**
: Async events are not sent when this option is specified. If SendAsyncText entry is not present in the conf file then a default value of 'yes' is taken by the driver.

## Scope of Settings

As mentioned above,configuration entries can be specified as either global values or per DiscoveryAddress or per target or per subnet or per SLP entry. The following paragraph explains the scope of these settings and precedence for conflicting entries.

If entries begin at column 1 of the conf file then they will be the global. If entries need to be made specific to DiscoveryAddress or target or subnet or SLP entry they have to appear after the corresponding 'DiscoveryAddress' or 'TargetName' or 'Subnet' entry and should NOT begin at first column (i.e., they have to be indented). For simplicity we refer to them as local entries. If there is a conflict of entries between global and local, then local ones will be used. Consider the example below:

OutgoingUsername=alice  
OutgoingPassword=wonderland1342  
LoginTimeout=20  
DiscoveryAddress=192.168.250.230  
OutgoingUsername=bob

OutgoingPassword=nyet1234

LoginTimeout=15  
DiscoveryAddress=192.168.250.240

In the above example, OutgoingUsername will be "bob" and OutgoingPassword will be "nyet1234" for all targets discovered under 192.168.250.230. (Local values override global ones). LoginTimeout used will be 20.

In case of DiscoveryAddress 192.168.250.240, "alice" and "wonderland1342" are the username and passwords used for authentication, however the logintimeout used is 15. 'LoginTimeout=20' had scope till another global 'LoginTimeout=' appeared.

If there is a conflict between 'local' entries under 'TargetName' and entries under 'Subnet' then local entries under 'Subnet' entry will be considered.

Consider the example below:  
LoginTimeout=25  
Subnet=192.168.250.0/24  
LoginTimeout=20

TargetName= iqn.1987-05.com.cisco:00.01c82dc85b33.fc8disk1  
LoginTimeout=30

In the above case lets assume that Target ' iqn.1987-05.com.cisco:00.01c82dc85b33.fc8disk1' is reachable through 192.168.250.230. The 'LoginTimeout' to be used in this case will be 20 seconds.

## Files

/etc/iscsi.conf
:

## See Also

***[iscsid](https://linux.die.net/man/8/iscsid)** (8)*

## Referenced By

**[iscsi-ls](https://linux.die.net/man/1/iscsi-ls)** (1)