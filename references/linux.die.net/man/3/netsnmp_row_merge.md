---
title: netsnmp_row_merge(3) - Linux man page
source: "https://linux.die.net/man/3/netsnmp_row_merge"
---

# netsnmp_row_merge(3) - Linux man page

## Name

row_merge - Calls sub handlers with request for one row at a time.

**Defines**

#define **ROW_MERGE_WAITING** 0
#define **ROW_MERGE_ACTIVE** 1
#define **ROW_MERGE_DONE** 2
#define **ROW_MERGE_HEAD** 3

**Functions**

**netsnmp_mib_handler** * **netsnmp_get_row_merge_handler** (int prefix_len)
: *returns a row_merge handler that can be injected into a given handler chain.*

int **netsnmp_register_row_merge** ( **netsnmp_handler_registration** *reginfo)
: *functionally the same as calling* **netsnmp_register_handler()** *but also injects a row_merge handler at the same time for you.*

**netsnmp_row_merge_status * netsnmp_row_merge_status_get (netsnmp_handler_registration *reginfo, netsnmp_agent_request_info *reqinfo, int create_missing)**
: *retrieve row_merge_status*

**int netsnmp_row_merge_status_first (netsnmp_handler_registration *reginfo, netsnmp_agent_request_info *reqinfo)**
: *Determine if this is the first row.*

**int netsnmp_row_merge_status_last (netsnmp_handler_registration *reginfo, netsnmp_agent_request_info *reqinfo)**
: *Determine if this is the last row.*

**int netsnmp_row_merge_helper_handler (netsnmp_mib_handler *handler, netsnmp_handler_registration *reginfo, netsnmp_agent_request_info *reqinfo, netsnmp_request_info *requests)**
: *Implements the row_merge handler.*

**void netsnmp_init_row_merge (void)**
: *initializes the row_merge helper which then registers a row_merge handler as a run-time injectable handler for configuration file use.*

## Detailed Description

Calls sub handlers with request for one row at a time.

This helper splits a whole bunch of requests into chunks based on the row index that they refer to, and passes all requests for a given row to the lower handlers. This is useful for handlers that don't want to process multiple rows at the same time, but are happy to iterate through the request list for a single row.

## Function Documentation

**netsnmp_mib_handler* netsnmp_get_row_merge_handler (int prefix_len)**

returns a row_merge handler that can be injected into a given handler chain.

Definition at line 28 of file row_merge.c.

Referenced by netsnmp_init_row_merge(), and netsnmp_register_row_merge().

**void netsnmp_init_row_merge (void)**

initializes the row_merge helper which then registers a row_merge handler as a run-time injectable handler for configuration file use.

Definition at line 358 of file row_merge.c.

**int netsnmp_register_row_merge (netsnmp_handler_registration * reginfo)**

functionally the same as calling **netsnmp_register_handler()** but also injects a row_merge handler at the same time for you.

Definition at line 42 of file row_merge.c.

**int netsnmp_row_merge_helper_handler (netsnmp_mib_handler * handler, netsnmp_handler_registration * reginfo, netsnmp_agent_request_info * reqinfo, netsnmp_request_info * requests)**

Implements the row_merge handler.

Definition at line 154 of file row_merge.c.

References netsnmp_row_merge_status::count, netsnmp_row_merge_status::current, netsnmp_agent_request_info::mode, netsnmp_mib_handler::myvoid, variable_list::name, variable_list::name_length, netsnmp_call_next_handler(), netsnmp_row_merge_status_get(), netsnmp_request_info::next, NULL, netsnmp_request_info::prev, netsnmp_request_info::processed, netsnmp_request_info::requestvb, netsnmp_handler_registration::rootoid, netsnmp_handler_registration::rootoid_len, ROW_MERGE_ACTIVE, ROW_MERGE_DONE, ROW_MERGE_HEAD, ROW_MERGE_WAITING, netsnmp_row_merge_status::rows, netsnmp_row_merge_status::saved_requests, netsnmp_row_merge_status::saved_status, SNMP_FREE, snmp_log(), and snmp_oid_compare().

Referenced by netsnmp_get_row_merge_handler().

**int netsnmp_row_merge_status_first (netsnmp_handler_registration * reginfo, netsnmp_agent_request_info * reqinfo)**

Determine if this is the first row.

returns 1 if this is the first row for this pass of the handler.

Definition at line 110 of file row_merge.c.

**netsnmp_row_merge_status* netsnmp_row_merge_status_get (netsnmp_handler_registration * reginfo, netsnmp_agent_request_info * reqinfo, int create_missing)**

retrieve row_merge_status

Definition at line 67 of file row_merge.c.

References netsnmp_agent_add_list_data(), netsnmp_agent_get_list_data(), netsnmp_create_data_list(), NULL, snmp_log(), and SNMP_MALLOC_TYPEDEF.

Referenced by netsnmp_row_merge_helper_handler(), netsnmp_row_merge_status_first(), and netsnmp_row_merge_status_last().

**int netsnmp_row_merge_status_last (netsnmp_handler_registration * reginfo, netsnmp_agent_request_info * reqinfo)**

Determine if this is the last row.

returns 1 if this is the last row for this pass of the handler.

Definition at line 130 of file row_merge.c.