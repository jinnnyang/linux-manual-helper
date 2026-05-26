---
title: sa1(8) - Linux man page
source: "https://linux.die.net/man/8/sa1"
---

# sa1(8) - Linux man page

## Name

sa1 - Collect and store binary data in the system activity daily data file.

## Synopsis

**/usr/lib64/sa/sa1 [ --boot |** *interval count* **]**

## Description

The **sa1** command is a shell procedure variant of the **sadc** command and handles all of the flags and parameters of that command. The **sa1** command collects and stores binary data in the */var/log/sa/sa* dd file, where the dd parameter indicates the current day. The *interval* and *count* parameters specify that the record should be written *count* times at *interval* seconds. If you do not specify these parameters, a single record is written.

The **sa1** command is designed to be started automatically by the cron command.

## Options

--boot
: This option tells **sa1** that the **sadc** command should be called without specifying the *interval* and *count* parameters in order to insert a dummy record, marking the time when the counters restarts from 0.

## Examples

To create a daily record of **sar** activities, place the following entry in your root or adm crontab file:

**0 8-18 * * 1-5 /usr/lib64/sa/sa1 1200 3 &**

## Files

*/var/log/sa/sa* dd

> Indicate the daily data file, where the **dd** parameter is a number representing the day of the month.

## Author

Sebastien Godard (sysstat <at> orange.fr)

## See Also

***[sar](https://linux.die.net/man/1/sar)** (1)* , ***[sadc](https://linux.die.net/man/8/sadc)** (8)* , ***[sa2](https://linux.die.net/man/8/sa2)** (8)* , ***[sadf](https://linux.die.net/man/1/sadf)** (1)* , ***isag** (1)*

[http://pagesperso-orange.fr/sebastien.godard/](http://pagesperso-orange.fr/sebastien.godard/)