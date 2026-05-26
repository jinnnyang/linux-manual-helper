---
title: pmdelprofile(3) - Linux man page
source: "https://linux.die.net/man/3/pmdelprofile"
---

# pmdelprofile(3) - Linux man page

## Name

**pmDelProfile** - delete **instance** (s) from the current PMAPI instance profile

## C Synopsis

**#include <pcp/pmapi.h>**

**int pmDelProfile(pmInDom** *indom* **, int** *numinst* **, int *** *instlist* **);**

**cc ... -lpcp**

## Description

The set of instances for performance metrics returned from a **[pmfetch](https://linux.die.net/man/3/pmfetch)** (3) call may be filtered or restricted using an instance profile. There is one instance profile for each context the application creates at the Performance Metrics Application Programming Interface (PMAPI), and each instance profile may include instances from one or more instance domains (see **[pmlookupdesc](https://linux.die.net/man/3/pmlookupdesc)** (3)).

**pmDelProfile** may be used to delete instance specifications from the instance profile of the current PMAPI context.

In the simplest variant, the list of instances identified by the *instlist* argument for the *indom* instance domain are removed from the instance profile. The list of instance identifiers contains *numinst* values.

The *indom* value would normally be extracted from a call to **[pmlookupdesc](https://linux.die.net/man/3/pmlookupdesc)** (3) for a particular performance metric, and the instances in *instlist* would typically be determined by calls to **[pmgetindom](https://linux.die.net/man/3/pmgetindom)** (3) or **[pmlookupindom](https://linux.die.net/man/3/pmlookupindom)** (3).

If *indom* equals **PM_INDOM_NULL** or *numinst* is zero, then all instance domains are selected for deletion. If *instlist* is *NULL* , then all instances in the selected **domain** (s) are removed from the profile.

To disable all available instances in all domains, use *pmDelProfile(PM_INDOM_NULL, 0, NULL)* . This is the only situation in which *indom* may be **PM_INDOM_NULL** .

## See Also

**[pmaddprofile](https://linux.die.net/man/3/pmaddprofile)** (3), **[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmfetch](https://linux.die.net/man/3/pmfetch)** (3), **[pmgetindom](https://linux.die.net/man/3/pmgetindom)** (3), **[pmlookupdesc](https://linux.die.net/man/3/pmlookupdesc)** (3), **[pmlookupindom](https://linux.die.net/man/3/pmlookupindom)** (3), **[pmnewcontext](https://linux.die.net/man/3/pmnewcontext)** (3), **[pmusecontext](https://linux.die.net/man/3/pmusecontext)** (3) and **[pmwhichcontext](https://linux.die.net/man/3/pmwhichcontext)** (3).

## Diagnostics

**PM_ERR_PROFILESPEC**

: *indom* was **PM_INDOM_NULL** and *instlist* was not empty

## Caveat

It is possible to delete non-existent instance domains and non-existent instances from an instance profile. None of the routines that use the instance profile will ever issue an error if you do this. The cost of checking, when checking is possible, outweighs any benefits.

## Referenced By

**[pcpintro](https://linux.die.net/man/3/pcpintro)** (3)