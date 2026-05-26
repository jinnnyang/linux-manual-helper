---
title: ibswportwatch(8) - Linux man page
source: "https://linux.die.net/man/8/ibswportwatch"
---

# ibswportwatch(8) - Linux man page

## Name

ibswportwatch.pl - poll the counters on the specified switch/port and report rate of change information.

## Synopsis

**ibswportwatch.pl** [-p <pause_time> -v -n <cycles> -G] <guid|lid> <port>

## Description

ibswportwatch.pl polls the port counters of the specified port and calculates rate of change information.

## Options

**-p <pause_time>**
: Specify a pause time (polling interval) other than the default.

**-v**
: Be verbose.

**-n <cycles>**
: Run for a set number of poll intervals and stop. (Default == -1 == forever)

**-G**
: The address provided is a GUID rather than LID.

## Author

Ira Weiny
: < *[weiny2@llnl.gov](mailto:weiny2@llnl.gov)* >