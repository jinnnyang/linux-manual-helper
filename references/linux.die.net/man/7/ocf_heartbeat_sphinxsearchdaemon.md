---
title: ocf_heartbeat_sphinxsearchdaemon(7) - Linux man page
source: "https://linux.die.net/man/7/ocf_heartbeat_sphinxsearchdaemon"
---

# ocf_heartbeat_sphinxsearchdaemon(7) - Linux man page

## Name

ocf_heartbeat_SphinxSearchDaemon - Manages the Sphinx search daemon.

## Synopsis

**SphinxSearchDaemon** [start | stop | monitor | meta-data | validate-all]

## Description

This is a searchd Resource Agent. It manages the Sphinx Search Daemon.

## Supported Parameters

**config**

: searchd configuration file (unique, optional, string, default /etc/sphinx/sphinx.conf)

**searchd**
: searchd binary (optional, string, default /usr/local/bin/searchd)

**search**
: Search binary for functional testing in the monitor action. (optional, string, default /usr/local/bin/search)

**testQuery**
: Test query for functional testing in the monitor action. The query does not need to match any documents in the index. The purpose is merely to test whether the search daemon is is able to query its indices and respond properly. (optional, string, default Heartbeat_Monitor_Query_Match_string)

## Supported Actions

This resource agent supports the following actions (operations):

**start**

: Starts the resource. Suggested minimum timeout: 20s.

**stop**
: Stops the resource. Suggested minimum timeout: 20s.

**monitor**
: Performs a detailed status check. Suggested minimum timeout: 20. Suggested interval: 10.

**meta-data**
: Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5.

**validate-all**
: Performs a validation of the resource configuration. Suggested minimum timeout: 20s.

## Example

The following is an example configuration for a SphinxSearchDaemon resource using the **crm** (8) shell:

: 
  ```
  primitive p_SphinxSearchDaemon ocf:heartbeat:SphinxSearchDaemon \
    op monitor timeout="20" interval="10" depth="0"
  ```

## See Also

**[http://www.linux-ha.org/wiki/SphinxSearchDaemon](http://www.linux-ha.org/wiki/SphinxSearchDaemon)_(resource_agent)**

## Author

**Linux-HA contributors (see the resource agent source for information about individual authors)**