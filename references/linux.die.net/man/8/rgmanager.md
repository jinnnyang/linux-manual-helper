---
title: "rgmanager(8): Resource Group Manager Daemon - Linux man page"
source: "https://linux.die.net/man/8/rgmanager"
---

# rgmanager(8) - Linux man page

## Name

rgmanager - Resource Group (Cluster Service) Manager Daemon

## Description

**rgmanager** handles management of user-defined cluster services (also known as resource groups). This includes handling of user requests including service start, service disable, service relocate, and service restart. The service manager daemon also handles restarting and relocating services in the event of failures.

## How It Works

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CLW4em5cCaoSMML6e_tMPhPasUKLWhq6GAduq5N78EMCNtwEQASCHifUBYImLxIT0E6AB0cDysALIAQGpAjR4PPjpv4M-qAMByAPLBKoE2gFP0MBocCG49lBZ9_0GDLYKKUAUgZ2QygL8FsBSJXC6dMvpjSI6XquUZtLPSK5nLgkQ_iMi9YL-t7Uc_87vDOKblUOjrzGUJpJKxjVQseDEfBsV8KDKeuXiJKePKtV6Nu4D5NMS0TPXF677a1lkggnAqVSzuYlO7fmSnDJ5OHgZbTQQyqL6YlukD_8-EHCbLgwBbPWg9XfnBGCHa-aQBtJpbN1xBE0lGWg7vR_AmKFGpWiPQp8ov3jhlkMCWAgiPUqwoaDWHkL9jYmX45gdmngOfeCsUPN8HvOr0sAEzviFpfcCiAWP-Z3qJqAGAoAHl7-NzwGoB6fMsQKoB-LYsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQKoB8LIsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WL7A8O7gspQDsQmduc4msxixyIAKAYoKWGh0dHBzOi8vd3d3LmFhcGFuZWwuY29tL2luZGV4X3R1aWd1YW5nMnZpZXcuaHRtbD9nYWRfc291cmNlPTUmZ2FkX2NhbXBhaWduaWQ9MTA0MjMzMzYwNzmYCwHICwHgCwGiDAOQAQGqDQJKUMgNAeoNEwjBy_Pu4LKUAxU-j38EHQQ7CwrwDQKIDgnYEwqIFA7QFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAA8KLzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgCIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIxMXz7uCylAMVPo9_BB0EOwsKEAEYASAAEgL_CfD_BwE&num=1&cid=CAQS0gEABaugfXxLSZxr_LZ3-b208KWVNi6_x4sgU1AJ_8_TMIRxyrFDA8es9vemTRuLifpuIe_KTXk4P1hC7k19jP22FwquQL7VVMgSw35wNjcLHtUoaQyLurdfpJirr31kKg0rmtgo6ScoskjZBiWdPV_UezsD4MuOVqEBS7j3375OzvUpsVFP5S25IEYFIAToZBlDzwb-Y2ivWpdz90OW8PUwY_EY23vZwd0EYBRZzsWQ4MUsIEG8qQjv7b8BgTnUN2ZJt6cXVMYVVCkrp5KksUFmBOwYAQ&sig=AOD64_1HcRU85SIJOtczUYySNs6aw6Kz_A&client=ca-pub-5823754184406795&rf=1&nb=2&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMIxMXz7uCylAMVPo9_BB0EOwsKEAEYASAAEgL_CfD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVoYhxVZor53-qjqVCc5PWO2Sjqae6SSykPX7J4QhUZ9XLduP4cW9lBfh9g4y3__2FhYREwV_xA82qYO7JtPp4EKEZks5KgrOLoJZ892ucHveWxO6VEQkLlnQkhIKp9h_udAlhmbOKN3VBBHTQz9ZZ404LALsXI0f7SFbK_fU3RqxdTAsbuczbukUTAJepwZzGtxP61MDe2J3HVd60Jk9XRcqsTWcYornAA8PUpHzwv564kjMhVmm4PtneAQn-zb7NjFFSxcRO77ApJxm17o_dw7Llu6uwIIyvSQbEcQGmIjGMEaxSR7cT9gvGm4ibRD52k--C2cya_RV3565GKU9XvC5a9xo1j0RjAmy6kHdK8gGf8ejUEWpda7ogDJURPmMsn6eXbrblebaC0asV4jnK4Ymjs3GWKLMMUyjeiYjpktfVJZPgo8Vr4uD_cqsj_ZzmE6J4ovCfqNqvtiYB9jzBLm_fHNt7nAxo80ULMiw2jiJqEj2rBKQykEfnQa-QX25pbSb058CLWSQ50lVcHtm1d01jHSDi2w5KBXT0_OjFjAhoCq36EbHqw_OrfiTiG-40hxhdnQbinKRzah0iwcODW-Z-LqeAzM-2fg6UTBnF7frHrWSykQ9uMu76PNt9hYo8zLahvbt82bNoCze8FNltOZ9M2XDK5_Bh4Yq_8IR__st8lrqGoCSifvTCRBo6aDNNWzaSusNO2TtKHL5NwWk8dAYXDVzu2916xdnrKj-BYv96zNt4PXJvh223Aztx9DzZd63O3NJPGMIMJ0KG8J73Ugk9dWMQ1JXTR-OMCr_Jc0xXbxIlwSlKuSQYUW_ptqolVU5SaxYnXVQiXV2zcxx9kcoKBtKjgyycGPT-oUoM_rm6FaKz7o0MsuA0iTt7QobyL-Fr9uOwwI4Hi5dTfps0i9v530KhSQN-B8A1DA8w_mXNIWpWDQpHjHO99D4tu1oIJlB2I_31TadnugzUObL1lF3MYSkkcwDec-8TVORbbmGay7G3Mrcr378YjvhEADSDtbdzknWZN-82nlBsbueD0Fbvg4o_jCuuEztK0sOvauFsjndbsOsHNUPflBGN0lTSlvconHCkZ5uk16_8zwkpJzA45DLyiKAKIP2xtuvDa9C5PfUHQMMdxDsypfqjrkIRO9kvBfygQqxsi0KV2iaL41Hgq8P1J-Y6rbBuonAFRePzXP0glWgZPdu4Nst30YaVUAxyIzB5c59fRSbrdMmt8czIaU7TVRGuS85_3kjsJ3gk3tZ7ScxZZ1qE3pYJHEZj-b06U-aY-gJ3iETdatdJd0cItbmxMETJfk0dU_SZkZh4qK9-AKrmyWedh-sAXCvQsEKvMNlBNY8EUpMQ0D0ewmMcBShL4FJTFKL1RfygGlsMn7x-AP1pcysEhwVXFoc2moAh4b0v7Q0w3poXFLUih-UYOaIaVy0E7xjtZmLGE0USFbHmkbvHS1mYWXu30VY1kQ2_ek7bhbWDS2RcON3_gKqnmvr_0WpNeHn9hIA9gc4dkBCSXfjmKJB3tyuUyMBPlcZBbRBOAh9J2IIekSPLQaiB3vtVfRSkQxqmEbEJi86pcn05tg3zB5KEnIuNW_bo6Q2_RfbDducpVIZKsPVfxOeHY7BZ8P8wYi7ZKwcHUwX1c-KivC4aUAgYnGlUS66z0jCmad8HLSC_cO0NBY01QZQ_CCLm-pS0hXKy6XiH5nw80H9w_V4AEeZ8mnlyboVzv1N_Yx1PjBSRP6ArWxY1ISLvUXdp0SRrEWVhQ47PFwrDGHJJPeA5Wp_4TzdCXR7KGUALP-CsfnuIxQhj1rboCshPdChfxxqu-KwqsJsT7d4sfeA4s7p3k4Ld7WDzZmRZMUx6OOvin66SqQsmVawFDoerkvD3kVurIu6Ev4SnDO6CY-s6zdKp2OVT7Jfe6_P0wjo40QM_-AS_QOrZqmmspc_lTfrxcayRlsNaTcP109dAOf5c2TexG5NV_ulAKMmF2hkHi7svhiDJnE5jZf-0U5uVZQeXpK0fkgC_2HaJcHgMJvXiHYbJ_VAz7AyjxPVD6YfF49TN-LnrbtyJcgbqEN4ZRxUr-FkJCT9_sx8C1pG4LkJ2DRFP4zH4_t9a-hxxkp4Bb_--6rJ8ipUydbZ0U28soypjWnD-KSsKc3JQVr2AfzS-BwNQ05cdU_RNMWFX6IP9qMUtt5kaP9UEvZp_gNINNiflzcZVDEnZp1k9s3rhjhkFmXqVmhhsPpmX0m-h5zWbC4dQD0nyTsTqgKzn9n76u7eD052-O3h5tZWfzpZLHVoo2lCZPgX-7yvhajXV3ZhfxCUZUzGSWgt8UKvKAM_Hiuj8ISEhBGCYHqqX9NB11xEN8_XZAYPGgY1ciWhlZ8WrXBBKBwmKHfJXOJknF7NlVHI8rXIv4ynjkK7Y0h5lMFJXKBI31LPg5rTLAdBePOtsgx54rB7uycYZasMBGI9-F4JxzHQJMGyXMR8DRrPpaeAw4PD4rXiLURoZb69I5Lkh1vGmt0TqTQKvzH_57JQO5o3NslKp_pV6gCLzyrEGpdDyIYXBeeFlzTCYh2yS9MrYqtLCH8sH88EoFdMC7ZANosN3kLR-ujIpODSks-ZMPBc7GP1hU8Qhb_8gG&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSnY1up4NE4KQEr_RmU2BsmjWZ-ugG-ck63v4yWaG8mINamj_FaV4l4NkOdbJkCMmSJguzws8LrolZvsXw31f8QGXEYPw)

The service manager is spawned by an init script after the cluster infrastructure has been started and only functions when the cluster is quorate and locks are working.

During initialization, the service manager runs scripts which ensure that all services are clear to be started. After that, it determines which services need to be started and starts them.

When an event is received, members which are no longer online have their services taken away from them. The event should only occur in the case that the member has been fenced whenever fencing is available.

When a cluster member determines that it is no longer in the cluster quorum, the service manager stops all services and waits for a new quorum to form.

## Configuration

Rgmanager is configured via cluster.conf. With the exception of logging, all of rgmanager's configuration resides with the **<rm>** tag. The general parameters for rgmanager are as follows:

**central_processing** - Enable central processing mode (requires cluster-wide shut down and restart of rgmanager). This alternative mode of handling failures externalizes most of rgmanager's features into a user-editable script. This mode is disabled by default.

**status_poll_interval** - This defines the amount of time, in seconds, rgmanager waits between resource tree scans for status checks. Decreasing this value may improve rgmanager's ability to detect failures in services, but at a cost of decreased performance and increased system utilization. The default is 10 seconds.

**status_child_max** - Maximum number of status check threads (default = 5). It is not recommended that this ever be changed. This simply controls how many instances of clustat queries may be outstanding on a single node at any given time.

**transition_throttling** - This is the amount of time the event processing thread stays alive after the last event has been processed. The default is 5 seconds. It is not recommended that this ever be changed.

**log_level** - DEPRECATED; DO NOT USE. Controls log level filtering to syslog. Default is 5; valid values range from 0-7. See **[cluster.conf](https://linux.die.net/man/5/cluster.conf)** (5) for the current method to configure logging.

**log_facility** - DEPRECATED; DO NOT USE. Controls log level facility when sending messages to syslog. Default is "daemon". See **[cluster.conf](https://linux.die.net/man/5/cluster.conf)** (5) for the current method to configure logging.

## Resource Agents

**Resource agents** define resource classes rgmanager can manage. Rgmanager follows the Open Cluster Framework Resource Agent API v1.0 (draft) standard, with the following two notable exceptions:

* Rgmanager does not call *monitor* ; it only calls *status*
* Rgmanager looks for resource agets in /usr/share/cluster
Rgmanager uses the metadata from resource agents to determine what parameters to look for in cluster.conf for a each resource type. Viewing the resource agent metadata is the best way to understand all the various resource agent parameters.

## SERVICES / RESOURCE GROUPS

A **service** or **resource group** is a collection of resources defined in cluster.conf for rgmanager's use. Resource groups are also called **resource trees.**

A resource group is the atomic unit of failover in rgmanager. That is, even though rgmanager calls out to various resource agents individually in order to start or stop various resources, everything in the resource group is always moved around together in the event of a relocation or failover.

## Startup Policies

Rgmanager supports only two startup policies,

**autostart** - if set to 1 (the default), the service is started when a quorum forms. If set to 0, the service is not automatically started.

Startup Policy Configuration: Recovery Configuration:

<rm>
<service name="service1" autostart="[0|1]" .../>
...
</rm>

## Recovery Policies

Rgmanager supports three recovery policies for services; this is configured by the **recovery** parameter in the service definition.

**restart** - means to attempt to restart the resource group in place in the event of one or more failures of individual resources. This can further be augmented by the **max_restarts** and **restart_expire_time** parameters, which define a tolerance for the amount of service restarts over the given amount of time.

**relocate** - means to move the resource group to another host in the cluster instead of restarting on the same host.

**disable** - means to not try to recover the resource group. Instead, just place it in to the disabled state.

Recovery Configuration:

<rm>
<service name="service1" recovery="[restart|relocate|disable]" .../>
...
</rm>

## Failover Domains

A failover domain is an ordered subset of members to which a service may be bound. The following is a list of semantics governing the options as to how the different configuration options affect the behavior of a failover domain:

**preferred node** or **preferred member** : The preferred node was the member designated to run a given service if the member is online. We can emulate this behavior by specifying an unordered, unrestricted failover domain of exactly one member.

**restricted domain** : Services bound to the domain may only run on cluster members which are also members of the failover domain. If no members of the failover domain are available, the service is placed in the stopped state.

**unrestricted domain** : Services bound to this domain may run on all cluster members, but will run on a member of the domain whenever one is available. This means that if a service is running outside of the domain and a member of the domain comes online, the service will migrate to that member.

**ordered domain** : The order specified in the configuration dictates the order of preference of members within the domain. The highest-ranking member of the domain will run the service whenever it is online. This means that if member A has a higher rank than member B, the service will migrate to A if it was running on B if A transitions from offline to online.

**unordered domain** : Members of the domain have no order of preference; any member may run the service. Services will always migrate to members of their failover domain whenever possible, however, in an unordered domain.

**nofailback** : Enabling this option for an ordered failover domain will prevent automated fail-back after a more-preferred node rejoins the cluster. Consequently, nofailback requires an ordered domain in order to be meaningful. When nofailback is used, the following two behaviors should be noted:

* If a subset of cluster nodes forms a quorum, the node with the highest priority in the failover domain is selected to run a service bound to the domain. After this point, a higher priority member joining the cluster will not trigger a relocation.
* When a service is running outside of its unrestricted failover domain and a cluster member boots which is a part of the service's failover domain, the service will relocate to that member. That is, nofailback does not prevent transitions from outside of a failover domain to inside a failover domain. After this point, a higher priority member joining the cluster will not trigger a relocation.
Ordering, restriction, and nofailback are flags and may be combined in almost any way (ie, ordered+restricted, unordered+unrestricted, etc.). These combinations affect both where services start after initial quorum formation and which cluster members will take over services in the event that the service has failed.

Failover Domain Configuration:
<rm>
<failoverdomains>
: <failoverdomain name="NAME" ordered="[0|1]" restricted="[0|1]" nofailback="[0|1" >
: <failoverdomainnode name="node1" priority="[1..100]" />
: ...
: </failoverdomain>

</failoverdomains>
...
</rm>

## Service Operations

These are how the basic user-initiated service operations (via **clusvcadm** ) work.

**enable** - start the service, optionally on a preferred target and optionally according to failover domain rules. In absence of either, the local host where clusvcadm is run will start the service. If the original start fails, the service behaves as though a relocate operation was requested (see below). If the operation succeeds, the service is placed in the started state.

**disable** - stop the service and place into the disabled state. This is the only permissible operation when a service is in the failed state.

**relocate** - move the service to another node. Optionally, the administrator may specify a preferred node to receive the service, but the inability for the service to run on that host (e.g. if the service fails to start or the host is offline) does not prevent relocation, and another node is chosen. Rgmanager attempts to start the service on every permissible node in the cluster. If no permissible target node in the cluster successfully starts the service, the relocation fails and the service is attempted to be restarted on the original owner. If the original owner can not restart the service, the service is placed in the stopped state.

**stop** - stop the service and place into the stopped state.

**migrate** - migrate the virtual machine to another node. The administrator must specify a target node. Depending on the failure, a failure to migrate may result with the virtual machine in the failed state or in the started state on the original owner.

**freeze** - freeze the service or virtual machine in place and prevent status checks from occurring. Administrators may do this in order to perform maintenance on one or more parts of a given service without having rgmanager interfere. It is very important that the administrator unfreezes the service once maintenance is complete, as a frozen service will not fail over. Freezing a service does NOT affect is operational state. For example, it does not 'pause' virtual machines or suspend them to disk.

**unfreeze** - unfreeze (thaw) the service or virtual machine. This command makes rgmanager perform status checks on the service again.

## Service States

These are the most common service states.

**disabled** - The service will remain in the disabled state until either an administrator re-enables the service or the cluster loses quorum (when the cluster regains quorum, the autostart parameter is evaluated). An administrator may enable the service from this state.

**failed** - The service is presumed dead. A service is placed in to this state whenever a resource's stop operation fails. After a service is placed in to this state, the administrator must verify that there are no allocated resources (mounted file systems, etc.) prior to issuing a disable request. The only operation which can take place when a service has entered this state is a disable.

**stopped** - When in the stopped state, the service will be evaluated for starting after the next service or node transition. This is considered a temporary state. An administrator may disable or enable the service from this state.

**recovering** - The cluster is trying to recover the service. An administrator may disable the service to prevent recovery if desired.

**started** - If a service status check fails, recover it according to the service recovery policy. If the host running the service fails, recover it following failover domain & exclusive service rules. An administrator may relocate, stop, disable, and (with virtual machines) migrate the service from this state.

## Virtual Machine Features

Apart from what is noted in the VM resource agent, rgmanager provides a few convenience features when dealing with virtual machines.

* it will use live migration when transferring a virtual machine to a more-preferred host in the cluster as a consequence of failover domain operation
* it will search the other instances of rgmanager in the cluster in the case that a user accidentally moves a virtual machine using other management tools
* unlike services, adding a virtual machine to rgmanager's configuration will not cause the virtual machine to be restarted
* removing a virtual machine from rgmanager's configuration will leave the virtual machine running.

## Command Line Options

-f

Run in the foreground (do not fork).

-d

Enable debug-level logging.

-q

Disable DBus signals which are normally sent when services change state.

-w

Disable internal process monitoring (for debugging).

-N

Do not perform stop-before-start. Combined with the *-Z* flag to clusvcadm, this can be used to allow rgmanager to be upgraded without stopping a given user service or set of services.

-C

Explicitly disable or enable CPG-based locking. The default is to enable this when RRP is turned on (which requires a cluster outage). This option MUST be the same on all hosts in the cluster and must only be enabled or disabled with all instances of rgmanager turned off.

## See Also

[http://sources.redhat.com/cluster/wiki/RGManager](http://sources.redhat.com/cluster/wiki/RGManager)

**[clusvcadm](https://linux.die.net/man/8/clusvcadm)** (8), **[cluster.conf](https://linux.die.net/man/5/cluster.conf)** (5), **[cpglockd](https://linux.die.net/man/8/cpglockd)** (8)

## Referenced By

**[foghorn](https://linux.die.net/man/8/foghorn)** (8), **[rgmanager_selinux](https://linux.die.net/man/8/rgmanager_selinux)** (8)