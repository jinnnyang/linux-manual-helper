---
title: globus-gram-audit(8) - Linux man page
source: "https://linux.die.net/man/8/globus-gram-audit"
---

# globus-gram-audit(8) - Linux man page

## Name

globus-gram-audit - Load GRAM4 and GRAM5 audit records into a database

## Synopsis

**globus-gram-audit** [--conf *CONFIG_FILE* ] [[--create] | [--update= *OLD-VERSION* ]] [--check] [--delete] [--audit-directory *AUDITDIR* ] [--quiet]

## Description

The **globus-gram-audit** program loads audit records to an SQL-based database. It reads **$GLOBUS_LOCATION** /etc/globus-job-manager.conf by default to determine the audit directory and then uploads all files in that directory that contain valid audit records to the database configured by the **globus_gram_job_manager_auditing_setup_scripts** package. If the upload completes successfully, the audit files will be removed.

The full set of command-line options to **globus-gram-audit** consist of:

## Files

The **globus-gram-audit** uses the following files (paths relative to **$GLOBUS_LOCATION** .

## Referenced By

**[globus-job-manager](https://linux.die.net/man/8/globus-job-manager)** (8)