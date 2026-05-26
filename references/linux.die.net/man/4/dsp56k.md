---
title: "dsp56k(4): DSP56001 interface device - Linux man pagetemu"
source: "https://linux.die.net/man/4/dsp56k"
---

# dsp56k(4) - Linux man page

## Name

dsp56k - DSP56001 interface device

## Synopsis

```
#include <asm/dsp56k.h>

 ssize_t read(int   fd  , void *  data  , size_t   length  );
ssize_t write(int   fd  , void *  data  , size_t   length  );

int ioctl(int   fd  , DSP56K_UPLOAD, struct dsp56k_upload *  program  );
int ioctl(int   fd  , DSP56K_SET_TX_WSIZE, int   wsize  );
int ioctl(int   fd  , DSP56K_SET_RX_WSIZE, int   wsize  );
int ioctl(int   fd  , DSP56K_HOST_FLAGS, struct dsp56k_host_flags *  flags  );
int ioctl(int   fd  , DSP56K_HOST_CMD, int   cmd  );
```

## Configuration

The dsp56k device is a character device with major number 55 and minor number 0.

## Description

The Motorola DSP56001 is a fully programmable 24-bit digital signal processor found in Atari Falcon030-compatible computers. The *dsp56k* special file is used to control the DSP56001, and to send and receive data using the bidirectional handshaked host port.

To send a data stream to the signal processor, use **[write](https://linux.die.net/man/2/write)** (2) to the device, and **[read](https://linux.die.net/man/2/read)** (2) to receive processed data. The data can be sent or received in 8, 16, 24, or 32-bit quantities on the host side, but will always be seen as 24-bit quantities in the DSP56001.

The following **[ioctl](https://linux.die.net/man/2/ioctl)** (2) calls are used to control the *dsp56k* device:

**DSP56K_UPLOAD**
: resets the DSP56001 and uploads a program. The third **[ioctl](https://linux.die.net/man/2/ioctl)** (2) argument must be a pointer to a *struct dsp56k_binary* with members *bin* pointing to a DSP56001 binary program, and *len* set to the length of the program, counted in 24-bit words.

**DSP56K_SET_TX_WSIZE**
: sets the transmit word size. Allowed values are in the range 1 to 4, and is the number of bytes that will be sent at a time to the DSP56001. These data quantities will either be padded with zero bytes, or truncated to fit the native 24-bit data format of the DSP56001.

**DSP56K_SET_RX_WSIZE**
: sets the receive word size. Allowed values are in the range 1 to 4, and is the number of bytes that will be received at a time from the DSP56001. These data quantities will either truncated, or padded with a null byte ('\0') to fit the native 24-bit data format of the DSP56001.

**DSP56K_HOST_FLAGS**
: 
  read and write the host flags. The host flags are four general-purpose bits that can be read by both the hosting computer and the DSP56001. Bits 0 and 1 can be written by the host, and bits 2 and 3 can be written by the DSP56001.
  
  To access the host flags, the third **[ioctl](https://linux.die.net/man/2/ioctl)** (2) argument must be a pointer to a *struct dsp56k_host_flags* . If bit 0 or 1 is set in the *dir* member, the corresponding bit in *out* will be written to the host flags. The state of all host flags will be returned in the lower four bits of the *status* member.

**DSP56K_HOST_CMD**
: sends a host command. Allowed values are in the range 0 to 31, and is a user-defined command handled by the program running in the DSP56001.

## Files

/dev/dsp56k

## See Also

*linux/include/asm-m68k/dsp56k.h* , *linux/drivers/char/dsp56k.c* , DSP56000/DSP56001 Digital Signal Processor User's Manual

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESELpFMtHsUUSArMIXjNEPFPc&pixel=true) ![https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRwWiARMPD4XMiYLcWEt746nmwuClXhjLAOMj20u38ots1kfPJvcfzhZJ9OdbiXPUBtQYzz-a2XW38SzhuKPl6uAvxCZA)