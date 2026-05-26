---
title: "papi_presets(3): PAPI predefined named events - Linux man page"
source: "https://linux.die.net/man/3/papi_presets"
---

# papi_presets(3) - Linux man page

## Name

PAPI_presets - PAPI predefined named events

## Synopsis

```
#include <papi.h>
```

## Description

The PAPI library names a number of predefined, or preset events. This set is a collection of events typically found in many CPUs that provide performance counters. A PAPI preset event name is mapped onto one or more of the countable native events on each hardware platform. On any particular platform, the preset can either be directly available as a single counter, derived using a combination of counters or unavailable.

The PAPI preset events can be broken loosely into several categories, as shown in the table below:

**PAPI Preset Event Definitions by Category:**

## Authors

Nils Smeds <[smeds@cs.utk.edu](mailto:smeds@cs.utk.edu)>

## Bugs

The exact semantics of an event counter are platform dependent. PAPI preset names are mapped onto available events in a way so as to count as similar types of events as possible on different platforms. Due to hardware implementation differences it is not necessarily possible to directly compare the counts of a particular PAPI event obtained on different hardware platforms.

## See Also

**[papi](https://linux.die.net/man/3/papi)** (3), **[papi_native](https://linux.die.net/man/3/papi_native)** (3), **[papi_enum_event](https://linux.die.net/man/3/papi_enum_event)** (3), **[papi_get_event_info](https://linux.die.net/man/3/papi_get_event_info)** (3), **[papi_event_code_to_name](https://linux.die.net/man/3/papi_event_code_to_name)** (3), **[papi_event_name_to_code](https://linux.die.net/man/3/papi_event_name_to_code)** (3)

## Referenced By

**[papi_add_event](https://linux.die.net/man/3/papi_add_event)** (3), **[papi_remove_events](https://linux.die.net/man/3/papi_remove_events)** (3)