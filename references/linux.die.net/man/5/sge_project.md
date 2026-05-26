---
title: sge_project(5) - Linux man page
source: "https://linux.die.net/man/5/sge_project"
---

# sge_project(5) - Linux man page

## Name

project - Sun Grid Engine project entry file format

## Description

Jobs can be submitted to projects, and a project can be assigned with a certain level of importance via the functional or the override policy. This level of importance is then inherited by the jobs executing under that project.

A list of currently configured projects can be displayed via the **[qconf](https://linux.die.net/man/1/qconf)** (1) **-sprjl** option. The contents of each enlisted project definition can be shown via the **-sprj** switch. The output follows the *project* format description. New projects can be created and existing can be modified via the **-aprj** , **-mprj** and **-dprj** options to **[qconf](https://linux.die.net/man/1/qconf)** (1).

Note, Sun Grid Engine allows backslashes (\) be used to escape newline (\newline) characters. The backslash and the newline are replaced with a space (" ") character before any interpretation.

## Format

A project definition contains the following parameters:

**name**

The project name as defined for *project_name* in **[sge_types](https://linux.die.net/man/1/sge_types)** (1).

**oticket**

The amount of override tickets currently assigned to the project.

**fshare**

The current functional share of the project.

**acl**

A list of user access lists (ACLs - see **access_list** (5)) referring to those users being allowed to submit jobs to the project.

If the **acl** parameter is set to NONE, all users are allowed to submit jobs to the project except for those listed in **xacl** parameter described below.

**xacl**

A list of user access lists (ACLs - see **access_list** (5)) referring to those users being not allowed to submit jobs to the project.

## See Also

**[sge_intro](https://linux.die.net/man/1/sge_intro)** (1), **[sge_types](https://linux.die.net/man/1/sge_types)** (1), **[qconf](https://linux.die.net/man/1/qconf)** (1), **access_list** (5).

## Copyright

See **[sge_intro](https://linux.die.net/man/1/sge_intro)** (1) for a full statement of rights and permissions.