---
title: "disksup(3): Disk Supervisor Process - Linux man pagetemu"
source: "https://linux.die.net/man/3/disksup"
---

# disksup(3) - Linux man page

## Name

disksup - A Disk Supervisor Process

## Description

*disksup* is a process which supervises the available disk space in the system. It is part of the OS_Mon application, see *****[os_mon](https://linux.die.net/man/6/os_mon)** (6)*** . Available for Unix and Windows.

Periodically checks the disks. For each disk or partition which uses more than a certain amount of the available space, the alarm *{{"{{"}}disk_almost_full, MountedOn}, []}* is set.

> On Unix:
> : All (locally) mounted disks are checked, including the swap disk if it is present.
> 
> On WIN32:
> : All logical drives of type "FIXED_DISK" are checked.

Alarms are reported to the SASL alarm handler, see *****[alarm_handler](https://linux.die.net/man/3/alarm_handler)** (3)*** . To set an alarm, *alarm_handler:set_alarm(Alarm)* is called where *Alarm* is the alarm specified above.

The alarms are cleared automatically when the alarm cause is no longer valid.

## Configuration

The following configuration parameters can be used to change the default values for time interval and threshold:

> *disk_space_check_interval = int()>0* :
> : The time interval, in minutes, for the periodic disk space check. The default is 30 minutes.
> 
> *disk_almost_full_threshold = float()* :
> : The threshold, as percentage of total disk space, for how much disk can be utilized before the *disk_almost_full* alarm is set. The default is 0.80 (80%).

See *****[config](https://linux.die.net/man/4/config)** (4)*** for information about how to change the value of configuration parameters.

## Exports

get_disk_data() -> [DiskData]

> Types:
> : 
>   DiskData = {Id, KByte, Capacity}  
>   Id = string()  
>   KByte = int()  
>   Capacity = int()

> Returns the result of the latest disk check. *Id* is a string that identifies the disk or partition. *KByte* is the total size of the disk or partition in kbytes. *Capacity* is the percentage of disk space used.
> 
> The function is asynchronous in the sense that it does not invoke a disk check, but returns the latest available value.
> 
> Returns *[{"none",0,0}]* if *disksup* is not available.

get_check_interval() -> MS

> Types:
> : 
>   MS = int()

> Returns the time interval, in milliseconds, for the periodic disk space check.

set_check_interval(Minutes) -> ok

> Types:
> : 
>   Minutes = int()>=1

> Changes the time interval, given in minutes, for the periodic disk space check.
> 
> The change will take effect after the next disk space check and is non-persist. That is, in case of a process restart, this value is forgotten and the default value will be used. See **Configuration** above.

get_almost_full_threshold() -> Percent

> Types:
> : 
>   Percent = int()

> Returns the threshold, in percent, for disk space utilization.

set_almost_full_threshold(Float) -> ok

> Types:
> : 
>   Float = float(), 0=<Float=<1

> Changes the threshold, given as a float, for disk space utilization.
> 
> The change will take effect during the next disk space check and is non-persist. That is, in case of a process restart, this value is forgotten and the default value will be used. See **Configuration** above.

## See Also

*****[alarm_handler](https://linux.die.net/man/3/alarm_handler)** (3)*** , *****[os_mon](https://linux.die.net/man/3/os_mon)** (3)***

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEOKfGmw5qkWdBbLl9iGy-JY&pixel=true) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTmKyZQQJPzfTvs8P1Bvh31WCF6HL6zV6FqHS0MJG4GzObYRYpR-hmzacUH9UX0T7e37W-RIK7rZyEXGKWYtYyf9S5aYA)