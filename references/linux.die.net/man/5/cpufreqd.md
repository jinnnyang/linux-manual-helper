---
title: "cpufreqd.conf(5): config file for cpufreqd - Linux man pagetemutemu"
source: "https://linux.die.net/man/5/cpufreqd.conf"
---

# cpufreqd.conf(5) - Linux man page

## Name

cpufreqd.conf - configuration file for **cpufreqd** (1)

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEHLMDR1tZbESlCpfV-bEy3w&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTRNKp4cxit10mEQcCJ58fJt4eVywbI_3dbpldVuKcOBmL-Yv1uSqS8_UFqX8HujwggpbKcSjnUJNoLaFzcgRrk98375w)

*cpufreqd.conf* is a simple text file containing rules to be used by ****cpufreqd** (1).**

**cpufreqd.conf** is divided into sections identified by [] and separated by blank lines. You need at least one [General] section and one or more [Profile] and [Rule] sections. Each [Rule] depends on previously defined [Profile] subsections.

Rule matching is done in the following way:

: 
  - the precedence of matching is "ac", "cpu_interval", "battery_interval", "programs" (from highest to lowest)
  
  - matching "ac" will gain 8 hits, "cpu_interval" 4 hits, "battery_interval" 2 hits and "programs" 1 hit. To ensure that the proper rule is applied, be sure that rule has the highest score for the applicable system state.
  
  - the 1st scan through rules will search for a 15 hits rule
  
  - the 2nd scan will search for more than 7 hits
  
  - the 3rd scan will search for more than 3 hit
  
  - the 4th scan will search for more than 1 hit
  
  - the first rule matching the requirement will have its profile applied (remember that the order of rules in your config file is important)
  
  - if no rule matches the current system status, the profile will not be changed

Note that no whitespace is allowed between name and value pairs. Lines which begin with # are considered comments and ignored.

## Sections

Acceptable configuration tokens and values include:

**[General]**

**poll_interval**
: An integer larger than 0, measures the interval between system status reading in seconds. (default: 1)

**pm_type**
: Can be either **apm acpi** or **pmu .** Depending on this value **cpufreqd** will try to read from /proc/apm, /proc/acpi or /proc/pmu. You will need to enable power management in your kernel configuration. (default: apm)

**pidfile**
: Specifies the file to write as its process identification file. (default: /var/run/cpufreqd.pid)

**acpi_workaround**
: 0 or 1 meaning disable and enable respectively. (default: 0) As some ACPI implementations are very cpu-consuming when reading the info file of system batteries. Cpufreqd implements a simple workaround that avoids reading that file except on initialization or reinitialization. This has the effect of needing to send an HUP signal if inserting a new battery, otherwise battery measurement won't be correct.

**verbosity**
: Verbosity level from 0 (less verbose) to 7 (most verbose), the default value only prints warning/error/critical messages. (default: 4)

**[Profile]**

**name**

An arbitrary and unique name for your profile. [REQUIRED]
**minfreq**
: An integer value representing the minimum frequency to set in /proc/cpufreq. This value can be both a percentage of the CPU full capacity or frequency in kHz, if you are using the 2.4 /proc/cpufreq interface, while it must be a frequency in kHz if you are using the newer sysfs interface available in 2.6 kernels. [REQUIRED]

**maxfreq**
: An integer value representing the maximum frequency to set in /proc/cpufreq. This value can be both a percentage of the CPU full capacity or frequency in kHz, if you are using the 2.4 /proc/cpufreq interface, while it must be a frequency in kHz if you are using the newer sysfs interface available in 2.6 kernels. [REQUIRED]

**policy**

Can be **powersave** or **performance** or any of the governors you compiled (see Documentation/cpufreq in your kernel source tree for more information). The CPU will be optimised for power saving or performance accordingly. [REQUIRED]

**[Rule]**

**name**

An arbitrary and unique name for your rule. [REQUIRED]

**ac**

Can be **on** or **off.** The rule will have a higher score if the A/C adapter is on or off as defined in this setting. (default: off)
**programs**
: The rule will have a higher score if one of the listed processes is running. This is a comma separated list. No white space is allowed between values. **cpufreqd** will try to match each process name with the configured process list. If you need to match against program from a specific location you have to supply the full path as search pattern.

**cpu_interval**
: The rule will have a higher score if cpu usage is between the values provided. Must be of the form %d-%d (e.g.: 10-100). Rules with overlapping cpu_intervals are allowed. (default 0-0 )

**battery_interval**
: The rule will have a higher score if battery percentage is between the values provided. Must be of the form %d-%d (e.g.: 10-100). (default 0-0)

**profile**
: A character string that must match a [Profile] section name property. [REQUIRED]

## Example

```
# cpufreqd.conf sample

# this is a comment
[General]
pidfile=/var/run/cpufreqd.pid
poll_interval=2
pm_type=acpi
verbosity=5 #(if you want a minimal logging)

[Profile]
name=hi_boost
minfreq=0%
maxfreq=100%
policy=performance

[Profile]
name=medium_boost
minfreq=33%
maxfreq=66%
policy=performance

[Profile]
name=lo_boost
minfreq=0%
maxfreq=33%
policy=performance

[Profile]
name=lo_power
minfreq=0%
maxfreq=33%
policy=powersave

# conservative mode when not AC
[Rule]
name=conservative
ac=off                   # (on/off)
battery_interval=0-100
cpu_interval=0-40
profile=lo_boost

# need some power
[Rule]
name=lo_cpu_boost
ac=off                   # (on/off)
battery_interval=0-100
cpu_interval=30-80
profile=medium_boost

# need big power (not if battery very low)
[Rule]
name=hi_cpu_boost
ac=off                   # (on/off)
battery_interval=30-100
cpu_interval=70-100
profile=medum_boost

# full power when AC
[Rule]
name=AC_on
ac=on                   # (on/off)
profile=hi_boost

# full power when watching DVDs and not AC
[Rule]
name=dvd_watching
ac=off                   # (on/off)
battery_interval=0-100
cpu_interval=0-100
programs=xine,mplayer
profile=hi_boost
```

## See Also

****[cpufreqd](https://linux.die.net/man/8/cpufreqd)** (8)**

## Author

George Staikos <[staikos@0wned.org](mailto:staikos@0wned.org)>

Mattia Dongili <[dongili@supereva.it](mailto:dongili@supereva.it)>

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEHLMDR1tZbESlCpfV-bEy3w&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaS38cQrTRqZWMjG3y1GkJU75ByBuSBwMKGERLiaVMQyS_uYk3wpn6Ou4JtSj5jwMq5vjbEg3Xs5nhL5LMk04cqExQ4PTw)