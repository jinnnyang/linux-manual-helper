---
title: "globus-job-cancel(1): Cancel GRAM batch job - Linux man page"
source: "https://linux.die.net/man/1/globus-job-cancel"
---

# globus-job-cancel(1) - Linux man page

## Name

globus-job-cancel - Cancel a GRAM batch job

## Synopsis

**globus-job-cancel** [-f | -force] [-q | -quiet] *JOBID*

**globus-job-cancel** [-help] [-usage] [-version] [-versions]

## Description

The **globus-job-cancel** program cancels the job named by *JOBID* . Any cached files associated with the job will remain until **globus-job-clean** is executed for the job.

By default, **globus-job-cancel** prompts the user prior to canceling the job. This behavior can be overridden by specifying the **-f** or **-force** command-line options.

## Options

The full set of options to **globus-job-cancel** are:

**-help** , **-usage**

: Display a help message to standard error and exit.

**-version**
: Display the software version of the **globus-job-cancel** program to standard output.

**-version**
: Display the software version of the **globus-job-cancel** program including DiRT information to standard output.

**-force** , **-f**
: Do not prompt to confirm job cancel and clean-up.

**-quiet** , **-q**
: Do not print diagnostics for succesful cancel. Implies **-f**

## Environment

If the following variables affect the execution of **globus-job-cancel** .

**X509_USER_PROXY**

: Path to proxy credential.

**X509_CERT_DIR**
: Path to trusted certificate directory.

## Referenced By

**[globus-job-run](https://linux.die.net/man/1/globus-job-run)** (1), **[globus-job-submit](https://linux.die.net/man/1/globus-job-submit)** (1), **[globusrun](https://linux.die.net/man/1/globusrun)** (1)