---
title: "rfcomm(1): RFCOMM config utility - Linux man pagetemu"
source: "https://linux.die.net/man/1/rfcomm"
---

# rfcomm(1) - Linux man page

## Name

rfcomm - RFCOMM configuration utility

## Synopsis

**rfcomm** [ *options* ] < *command* > < *dev* >

## Description

**rfcomm** is used to set up, maintain, and inspect the RFCOMM configuration of the Bluetooth subsystem in the Linux kernel. If no **command** is given, or if the option **-a** is used, **rfcomm** prints information about the configured RFCOMM devices.

## Options

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEAOYA7u0gRe6Q8WPggfyuHk&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaT9h-G2ugTnmYvSCra25-GDBK-XZ1KiNeEYb1Ta4p8AoagunKUUdVnCvTDb-4bHHmKrKImrlYhpaWBG9lEBRqW_QjCwyQ)

**-h**
: Gives a list of possible commands.

**-a**
: Prints information about all configured RFCOMM devices.

**-r**
: Switch TTY into raw mode (doesn't work with "bind").

**-f** *<file>*
: Specify alternate config file.

**-i** *<hciX> | <bdaddr>*
: The command is applied to device **-A** Enable authentication. **-E** Enable encryption. **-S** Secure connection. **-M** Become the master of a piconet. hciX , which must be the name or the address of an installed Bluetooth device. If not specified, the command will be use the first available Bluetooth device.

**-A**
: Enable authentification

**-E**
: Enable encryption

**-S**
: Secure connection

**-M**
: Become the master of a piconet

**-L** *<seconds>*
: Set linger timeout

## Commands

**show** *<dev>*
: Display the information about the specified device.

**connect** *<dev> [bdaddr] [channel]*
: Connect the RFCOMM device to the remote Bluetooth device on the specified channel. If no channel is specified, it will use the channel number 1. If also the Bluetooth address is left out, it tries to read the data from the config file. This command can be terminated with the key sequence CTRL-C.

**listen** *<dev> [channel] [cmd]*
: Listen on a specified RFCOMM channel for incoming connections. If no channel is specified, it will use the channel number 1, but a channel must be specified before cmd. If cmd is given, it will be executed as soon as a client connects. When the child process terminates or the client disconnect, the command will terminate. Occurences of {} in cmd will be replaced by the name of the device used by the connection. This command can be terminated with the key sequence CTRL-C.

**watch** *<dev> [channel] [cmd]*
: Watch is identical to **listen** except that when the child process terminates or the client disconnect, the command will restart listening with the same parameters.

**bind** *<dev> [bdaddr] [channel]*
: 
  This binds the RFCOMM device to a remote Bluetooth device. The command did not establish a connection to the remote device, it only creates the binding. The connection will be established right after an application tries to open the RFCOMM device. If no channel number is specified, it uses the channel number 1. If the Bluetooth address is also left out, it tries to read the data from the config file.
  
  If **all** is specified for the RFCOMM device, then all devices that have **bind yes** set in the config will be bound.

**release** *<dev>*
: 
  This command releases a defined RFCOMM binding.
  
  If **all** is specified for the RFCOMM device, then all bindings will be removed. This command didn't care about the settings in the config file.

## Author

Written by Marcel Holtmann <[marcel@holtmann.org](mailto:marcel@holtmann.org)>.