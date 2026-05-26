---
title: "doneq(5): Hyla FAX outbound job description - Linux man page"
source: "https://linux.die.net/man/5/doneq"
---

# doneq(5) - Linux man page

## Name

doneq/q* - *Hyla FAX* outbound job description

## Description

Files in the **doneq** directory specify completed transmission job requests. These files are created by **hfaxd** (8C), when submitting a job on behalf of **[sendfax](https://linux.die.net/man/1/sendfax)** (1) or **[sendpage](https://linux.die.net/man/1/sendpage)** (1). Job description files also reside in the **sendq** directory; they are moved from there to the doneq directory by **faxq** (8C) when a job completes.

Job description files are ASCII files as described in **sendq** (5F).