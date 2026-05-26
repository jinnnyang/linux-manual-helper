---
title: "stunnel(8): universal SSL tunnel - Linux man page"
source: "https://linux.die.net/man/8/stunnel"
---

# stunnel(8) - Linux man page

## Name

stunnel - universal SSL tunnel

## Synopsis

**Unix:**

: **stunnel** [<filename>] | -fd n | -help | -version | -sockets

**WIN32:**
: **stunnel** [ [-install | -uninstall | -start | -stop] [-quiet] [<filename>] ] | -help | -version | -sockets

## Description

# 无法访问此网站

**googleads.g.doubleclick.net** 意外终止了连接。

请试试以下办法：

- 检查网络连接
- [检查代理服务器和防火墙](https://linux.die.net/man/8/stunnel#buttons)

ERR_CONNECTION_CLOSED  重新加载   详情  请检查您的互联网连接是否正常 请检查所有网线是否都已连好，然后重新启动您可能正在使用的任何路由器、调制解调器或其他网络设备。  在防火墙或防病毒设置部分设为允许 Chrome 访问网络。 如果它已在可访问网络的程序列表中，请尝试将它从该列表中移除，然后重新添加到其中。  如果您使用代理服务器… 依次前往 Chrome 菜单 >“设置”>“系统”>“打开您计算机的代理设置”>“网络和 Internet”>“代理”，然后取消选择“自动检测设置”。   **googleads.g.doubleclick.net** 意外终止了连接。 ![](data:image/png;base64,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) ![](data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAACY4AAADCCAMAAADT9DSoAAAANlBMVEUAAADa2tr/////9/e5ubn39/dTU1P29vbv7+/+/v74+Pjw8PD///9ZWVlfX1/z8/P5+fn///9RgilMAAAAEnRSTlMA///////////////2////9gn80juWAAAR/UlEQVR4AezdAW+jOBPG8QcgVPv9P+xqHQPvu9nrTWWd1enNuY7D/ydpS+gwdqRq44yN0WUBAAAAAAAA06u/sVPPbZZ0/Ie5LNvIEWbRu11msCsK7duYZM4OcaWzf1+rVk13fbTpj1SctXMWZJHluSLYTmxlUBlVxJlkZz/py2a/txeV/o1qls9B3q55/TALAAAAHa16KeU340nT4+gKZq36LesYPMIsWmR2mbGuqGvZxqkrOsct+wNgOAYA2Gy6bysmEo3N/71HKhWzg+W1haTCZqdr06Blu5tSvS/GpLIhAAzHmsxMWyWsqJA980zxKinb+4zWxh4Zs46RIyoVosWqRGNcYRGOrJE2zCTjjzsD+SwysJLTFXdaRCjf+DA7P74yeTvmrdtUKCTWjr2uaZIAoHR7k5a3H+oLANZX+W4zdf4WjFmHP+IyrM616/ucQ+S1nFO3FWTn/r6Gsbi50Sb+3l+aykxk5Q5Mu9xstTshK20UL5MAMBwbzsmyXgCF22yD5OVx/EthAMBw7NSobP1Yh2qV7X4WyjF/shLMIio5Xrw2tsTrY/3XjQXiLPYMxFktLZ7v3O04azRYA/+z9stL3s0Zk/ibHkqvqUwA2Opzl9ock5B2J2Qtn50t5ky38txW6R8AhmM9xt4w/mrVnyMpB3I8MjyOKyyimqO9+r2O16sRswdZtv+HNN01KGRJK/1tmfdhbZ4Xq67AtoS11wDwcLsLAK49HEvhqvrU9O7Po2HudpVAq0Udn0bocfQ4DuRo0NOB7nXsULPrsG7s9MUZ/zouTV3Wj0lZq6Z7juyclFQe1yYh7ZxxXJvKBJvsd+XvTbKTQHxtc+u8WPXyJp3Fh8kkAAAAhmMxzu/G/WHWccF7HesWazVYswOw0l/L++zAvmP1Oy0BoLr5a8WmIsC9lasdBVgeE8sMgOHYFl4nczZ7lqRsPVez3Nle2/qxXrvhN8hh903CqmB7uGYX3x/sDOdzaLj/2BTNB8Ahf1NerNz+DgAAwHCs/Vox9hdr2Yp/tzFqYw1XrZ1C9KmYSdrKab+tOh+42XXldqxJFf8Q95VrN5lUucuzov4+gP5r3TDrwqb/E4BLur39KI57AYCVfccra7v65Lb1Y4HqU7O9wQbdocvqUezcD3PuR3HcCwCsTGEAYDf+v4+TCkn1M/Wz9d8l/7X1vvj7l+wAAMMxoMeu+vErAhW45nVB92O/JpXOxndVtr+78tTkiiu/fFlctnqvHXcBAOtYS/incq/9oNPyALic27xrmeef6goAVqFc21Vfy9Uot+ptXozVf/y76nuvWKox8Tbsmn2op23i3MW+eAAYjn11YuOsTlUAgN9ttoHt8jj+JQBgOAb+GOKrvLr0yiIWixngaZvUxd5lgf3jyQuGYw5n5RwANH1wW3LHOyNT5WUtvpBav6n2/dwcwR0BDMfy06wb8++XewRzG9aPlfWfwBUXqEpNMqczTq3j2t9dGYg7Ncnisuw/wOkuAGBX/n4A4CYAoDrWFQ5lrboiIGvVdM/Vebq6Mn6TNt+F23u8U1JU8aasqzGBftb7M38y7zA7P86y5SBvPG+p2dxNojoGADyzEsD4qI41GtP3Xze2+r8jxHPHOXKuofqY5aAcG9+hHzyzEgBWCQB4ZmVgpvLr85VXAYDhGLIOzZ9G/HbYfWYNWrFVOtdQ26F/0TMBz6x81uei5Opv6x9buVNe8to3jOSIKSXnWqpDDURaZe0YAAAA1bEOY++ee56tzv3Bao5GuQ9X1coTYfnmSt9irVj+rPUCxVnboZ/a2MjKzV0796RDZ+wO0Jb93AQ8S93p6NVqJR4AAACsHUO80neEIoqVYYEcplihVrRyHfv7g6u1qwTAPbNScXTIS94WNVCbI5r/dSXpGKjVSwKA2zz/tJ8f+efp3GFFZn/+pJbqPazP2Mb7WSYHsI783cYh3F52rvEyJlv+JrmPatQh442o1caiOcor5korPSxda2O2O1m3XrHzmP18QQBm5+gjW2yHVg+75noAYHuTljfpJgBogclKnjdpEcH1Z/5W1kArr10bszrYx9rY0nV3MuS//p3u2b+Va8mCt6EfzFefq03tp0TTp/eUe+cRskrkbZ+3vvfY5pyyTs62Z2ef7QqvDq0yHAOA2ywbHD+OfwnAeKiOdRh793C41niZLHO0zN20PmYttG/le+0d60+7ngfO3Y6zXheA1RmTu7Vq8QAAm698IpvKHsbfVHJflVr2s5yvBBg0Yli2m5cjonUr6wB/XFYfu3Kf8PHvebqrK8SrBtnieuUlb7F+bHMuo9yaDVdW/7vo1SrPrASA25setrcf6gkA1qG+2wzA1sDF16a5cjt2LLGIAFcrSXN9z31qUdW9+JcufcK5T/f1URs7/LNs9cjUOD4itbwqBdImXRpAdQwAbvbzdQFg7RhgtTHqY7YXf3muR5+Qle0nhv94yn3ykjf+2LD4vFn8HXdvdVZHAAAAWIf5bjOALHPE9zYL5u4vh3q7fH4ucMVejVia18aWyrn9S704JU36Y9LpijPt4zzOb42bKnFdAQDVMQC46YUBoDoGHFKz2tiuXYvnCosvrrcIRxvOVmL2IqPvnfyPvXvRkRMHogAKYdT//70ImH3WitHGkTXuCpQ4Z59NsD2iETE3hWGEujHXG/2m9zvwNH9HJVfVUaVjAADSsYajaJ1YOEbfjdl9fNinPWf/Rpv+BG6ZxsnGAOqTjgEASMcgaTWwSIiiRXo2tvf/VL85FYynHP/5d//TlfEsZv7TlXlPS86eqqyv9Yx5hX7123j3pPox6RgAgHRsfO5dp27suKx2Tj62T3tfi9hvMBv7yzJeaZZSMQfEFVm/tfpdJ6RjAABqx9pzb+Rj/VlXTz7WNjBGo0Xs+159Kd+sMqqrygz1Y/pVP7ZdOKp0rD4AQDqmfkySl+1Xb27ce1sM2L+R2oX0fOyNT0PO0+d4f5e9q3J+c38AascAAKRjcL98bBlokZnaLZ0VcNlA/dim39x+k+rH1t9WP7Y1JjsfP9nnuHTUS9MxAAA+Kt3btHGcjuRRd48Cqd1ym7xutN4rnsQc70/dGIDaMQAA6RjXO4rv8YAV1GLbafvy5vX258QkaE5LmGYrjvVSP9ZR8aPf/H5H6sfWod/jfnyjkuvoXGfs2lEvTccAAPi4yb2NNcd4bGYW2VjV+rHoR90YcK3ty+RmKzCqdAwAQO0YyMf2+He4dQXZnNDrrGqshfgzlsbnGv3+4+O/7du/KcjxvX6jz5sfh6gfa30e89E4CltqzXLre/1VJnZIxwAApGO9c+8CDnVjpK1ftk/vE8nV3L9fO0vr769dQfbGGq9ZzRhYmatz/f5zivbP5yNv1NAY9XnpGACAdOz1zRX3X+Nvt4JC9sjGUkXqVZOqMSLnCNtPntk/7t9vvPXw5Bh6X2OkL9cfhz5rZv3YBSsfnEfarMoPACAd60yxeubea5H7NKjh86r9CvysQPm8tMN2bnfNqNIxAABPVgJAQr1OjX4/T/0eb8yFtvPnAsdhzVsF/7K6sZF3TkrHAACkY9mzVwCA4zajSscAAKRjr1MqBgDjq0wd7W236neOVdmz0pcCxyFmAmt72+BR+NH+SZPPw17SMQAA6dga8723zr1hmfb6LULiGPkAkI4BAEjH8r0e+75KCdjS+JW/tu+XtAjtFpliDHiarbGtQL95ChyHtXNblaO9SccAAKRjnV4x/33b3HudeJjIgRrJ1f7PP/kt+jO7aDFc4dU/BgBqxwAAeJt5gjK1Y/uFLZZGiz1anPbaT59O+8W48SuxtWsMAJ6SjgEA4MlKiDqp9pOF+S36K8rO2/f/fQr7lxH209beMQB4cjoGAACwLAVaJIwQbQB4djoGAAAAAAAAYN0xAF5eYEKVM9AZq3YMAEA6BkBCMrF+/XBPOAOdsdIxAADpGAAJNTtrM3qA689AZ6x0DABAOgZAfs1OO4CAa85AZ2zJdAwAgDmmqABU0C7R6WzabgwJZ+D62JNuvWM6BgCA2jEAz8M9sY4H1I4BACAdA+DVX+UCSMcAAKRj+dULNb0S7iQd1fzvBN+d65Wj6jsh/7uTjgEAlDRXmre/prVnteACqxknHIPe1mWOSv5Ryr9H7x+x8qhxtON7zP8ZXK9cr1yv8rleqR0DAFA7RlWvafVzXHt/XOn4q+bBdcL1yvXKk5UAAMzJM92EWXx+zUh+bUD+/D7vT9VlKfXvbOURrleuV2RwvZKOAQAUNZ/v3HJmuu3+3ZlTt0agfX6Pn2PuctvHz/WK+3K9cr2SjgEAAAAAAADFzN6R3vZHe3ew27YORGH4DDHLbu77P2Q3WQ40FygCI0xpj0xJjST8H9A2qugTZ3cwZqiFnDoHAACwdwwAAODKXLfW5JoXWoocci4NAACmYwAAALDVjW3RvD7n3LOxTmghp8jZBgAAeF2guotlvoi5FG/mNDaXAwCAu7OXXcjVianG0/rmF0Vz2q2ONbm2C4mcA+djAADA325CbZkpY95/x1iT80u2pjdm9/WHAAAArsTfH0s1LW+VMY/ht40ipypjD6b88vUvCtkNAABAHWvdrXKwVW8a2zhos+J26qIAAAC8no3ND8ia5FXO7GysY8przscAAAD87RLlkqIcbNWlztcO2kyd+w3IUiYAAMAxsA9t7oWH5dj5Hr6ZqdPKvPjPCAAAdaxNvnJ82zfnmFYyXVdSfgAAoI51166Ce9WjmtzrmDrHtJpduj9lMh8DAIA6doCIuthdj+3byEwAAIA6Nr4salSrY2vxcrHtVWvysz9lKk80I2M+BgAA2pEvdp/rdfuPmVKZn/0idaIOBQAA4IPTJ0r1Ute5WI5bW6pn6+N6OZWjHJ54kXM5gyQpD83ZDgAA+GjcFa512vJ6bBYbc2xw0qu96BCWawpUms4CAADA9c+EXCOuUMW0leV+J7IORm2zOT2bzxm98vic7QAAgI9OuQg9xMxYq41K2CPMV+dY96/likck5Yo+ZtqP6cQAAADTMX+0se8Nz3+w8aRtmo+lCrM5tuf7sR/LmQcAAHWsPa5C8r45DVtUjMdaTUNdMYuvWa4Y5di3NmB5umdXmgAAALbxw1MfTS4e3ev9KVnxO4wm5VSHsj56fi+aTedIUvYJNpUz/g1I2zXnwgAAYCu/y0cb+KN4DynZ3qOvNAEAAJy6jnkMplcuhULyvlK9Fl9iunj/8nFoEZKy2btjtttRZnbOTz3tTDkAAKDQdCh3H5Q+7xb4P+wHZ2tQAAAA7Vkzi/j7KUfuLwPGORqK+BbbqrqTuU9JMqVuzexUOQAAoOA/EuqhCXm/z/IYtAEAAK+fR7mNK/bpY3Qf9o0BAMDescO4CwAAgOnYYfzJ8ysBAADQDhhYub4JjQEAAKDpXwgVKGwAAIA6pkV/iXhy+epVS0TUc7Y6JzUjBQAAwHTM9U0MLwEAAOAvb8W65YWQFN5fO8dWAAAArOlX8VgSmtX1uvDYv3elAAAAOOjitZB3Ba8TAgAAoI5paeGDI/VDz4S0qDfOiaJzjXPS9LacX9Aj504AAGA65uM2BgAAAO/HWk/vx7i7LRpZWl3JipxuPJard46lnjOlaqYCOVcAAADTseiDn3Q6to4BAAD4eEhVKdYvbZ+ctPe2NOXW+Y+pRg4AANiTPzvXohQ80BIAAGA71wZL/XHlfM6EVMW0ATkAAOD4OrY0heT1nq8Ytagu57uYaWNpk20MAACAgy5CXnw3AAAA+MpN+F4OtYqcGGZElZPGcAwAANxaG5WsUCGiaFGj214sHEvaGAAAuLU2u69+WbEg9CkihqUuVuQkbQwAANyZj3pUi683Qp2o21iXUy0qpYw2BgAAbsunTnFdVOtzXPHWtrEP/ZKt3kCWekh9CAAA4Dr8WY8KSfJ+UbxsY0Wv876J+Ts5aYzGAADA7RT769suh7YuiienX0SV08/HZHUZYzZ2DwAAUMeKQrZoqMgJySVFP2KrC9modHnIpc+/eh8CAAC4Fi+24v8Rk2WsL3bR/+e8ePwBAAC4PFOpTRSoI3P+0x+/VWpybRNaTpfTpFO9HwAAsI2rtGjCgTm/BQAAcB+mW2vy7bOfk+U0STrZzwUAAOY1ATgnAADTMfrmcracLuEs7wcAADAdAwAAuLD/AQPLUxmjjeldAAAAAElFTkSuQmCC)

The **stunnel** program is designed to work as *SSL* encryption wrapper between remote clients and local ( *inetd* -startable) or remote servers. The concept is that having non-SSL aware daemons running on your system you can easily set them up to communicate with clients over secure SSL channels.

**stunnel** can be used to add SSL functionality to commonly used *Inetd* daemons like POP-2 , POP-3 , and IMAP servers, to standalone daemons like NNTP , SMTP and HTTP , and in tunneling PPP over network sockets without changes to the source code.

This product includes cryptographic software written by Eric Young ([eay@cryptsoft.com](mailto:eay@cryptsoft.com))

## Options

< **filename** >

: Use specified configuration file

**-fd n** (Unix only)
: Read the config file from specified file descriptor

**-help**
: Print **stunnel** help menu

**-version**
: Print **stunnel** version and compile time defaults

**-sockets**
: Print default socket options

**-install** ( NT/2000/XP only)
: Install NT Service

**-uninstall** ( NT/2000/XP only)
: Uninstall NT Service

**-start** ( NT/2000/XP only)
: Start NT Service

**-stop** ( NT/2000/XP only)
: Stop NT Service

**-quiet** ( NT/2000/XP only)
: Don't display a message box when successfully installed or uninstalled NT service

## Configuration File

Each line of the configuration file can be either:

• an empty line (ignored)

• a comment starting with ';' (ignored)

• an 'option_name = option_value' pair

• '[service_name]' indicating a start of a service definition

**GLOBAL OPTIONS**

**chroot** = directory (Unix only)
: 
  directory to chroot **stunnel** process
  
  **chroot** keeps **stunnel** in chrooted jail. *CApath* , *CRLpath* , *pid* and *exec* are located inside the jail and the patches have to be relative to the directory specified with **chroot** .
  
  To have libwrap ( TCP Wrappers) control effective in a chrooted environment you also have to copy its configuration files (/etc/hosts.allow and /etc/hosts.deny) there.

**compression** = zlib | rle
: 
  select data compression algorithm
  
  default: no compression
  
  zlib compression of OpenSSL 0.9.8 or above is not backward compatible with OpenSSL 0.9.7.
  
  rle compression is currently not implemented by the OpenSSL library.

**debug** = [facility.]level
: 
  debugging level
  
  Level is a one of the syslog level names or numbers emerg (0), alert (1), crit (2), err (3), warning (4), notice (5), info (6), or debug (7). All logs for the specified level and all levels numerically less than it will be shown. Use **debug = debug** or **debug = 7** for greatest debugging output. The default is notice (5).
  
  The syslog facility 'authpriv' will be used unless a facility name is supplied. (Facilities are not supported on Win32.)
  
  Case is ignored for both facilities and levels.

**EGD** = egd path (Unix only)
: 
  path to Entropy Gathering Daemon socket
  
  Entropy Gathering Daemon socket to use to feed OpenSSL random number generator. (Available only if compiled with OpenSSL 0.9.5a or higher)

**engine** = auto | <engine id>
: 
  select hardware engine
  
  default: software-only cryptography
  
  There's an example in ' EXAMPLES ' section.

**engineCtrl** = command[:parameter]
: 
  control hardware engine
  
  Special commands " LOAD " and " INIT " can be used to load and initialize the engine cryptogaphic module.

**fips** = yes | no
: 
  Enable or disable FIPS 140-2 mode.
  
  This option allows to disable entering FIPS mode if stunnel was compiled with FIPS 140-2 support.
  
  default: yes

**foreground** = yes | no (Unix only)
: 
  foreground mode
  
  Stay in foreground (don't fork) and log to stderr instead of via syslog (unless **output** is specified).
  
  default: background in daemon mode

**output** = file
: 
  append log messages to a file instead of using syslog
  
  /dev/stdout device can be used to redirect log messages to the standard output (for example to log them with daemontools splogger).

**pid** = file (Unix only)
: 
  pid file location
  
  If the argument is empty, then no pid file will be created.
  
  *pid* path is relative to *chroot* directory if specified.

**RNDbytes** = bytes
: 
  bytes to read from random seed files
  
  Number of bytes of data read from random seed files. With SSL versions less than 0.9.5a, also determines how many bytes of data are considered sufficient to seed the PRNG . More recent OpenSSL versions have a builtin function to determine when sufficient randomness is available.

**RNDfile** = file
: 
  path to file with random seed data
  
  The SSL library will use data from this file first to seed the random number generator.

**RNDoverwrite** = yes | no
: 
  overwrite the random seed files with new random data
  
  default: yes

**service** = servicename
: 
  use specified string as the service name
  
  **On Unix:** *inetd* mode service name for TCP Wrapper library.
  
  **On NT/2000/XP:** NT service name in the Control Panel.
  
  default: stunnel

**setgid** = groupname (Unix only)
: *setgid()* to groupname in daemon mode and clears all other groups

**setuid** = username (Unix only)
: *setuid()* to username in daemon mode

**socket** = a|l|r:option=value[:value]
: 
  Set an option on accept/local/remote socket
  
  The values for linger option are l_onof:l_linger. The values for time are tv_sec:tv_usec.
  
  Examples:
  
  ```
  socket = l:SO_LINGER=1:60
      set one minute timeout for closing local socket
  socket = r:TCP_NODELAY=1
      turn off the Nagle algorithm for remote sockets
  socket = r:SO_OOBINLINE=1
      place out-of-band data directly into the
      receive data stream for remote sockets
  socket = a:SO_REUSEADDR=0
      disable address reuse (enabled by default)
  socket = a:SO_BINDTODEVICE=lo
      only accept connections on loopback interface
  ```

**syslog** = yes | no (Unix only)
: 
  enable logging via syslog
  
  default: yes

**taskbar** = yes | no ( WIN32 only)
: 
  enable the taskbar icon
  
  default: yes

**SERVICE-LEVEL OPTIONS**

Each configuration section begins with service name in square brackets. The service name is used for libwrap ( TCP Wrappers) access control and lets you distinguish **stunnel** services in your log files.

Note that if you wish to run **stunnel** in *inetd* mode (where it is provided a network socket by a server such as *inetd* , *xinetd* , or *tcpserver* ) then you should read the section entitled *INETD MODE* below.
**accept** = [host:]port
: 
  accept connections on specified host:port
  
  If no host specified, defaults to all IP addresses for the local host.

**CApath** = directory
: 
  Certificate Authority directory
  
  This is the directory in which **stunnel** will look for certificates when using the *verify* . Note that the certificates in this directory should be named XXXXXXXX .0 where XXXXXXXX is the hash value of the DER encoded subject of the cert (the first 4 bytes of the MD5 hash in least significant byte order).
  
  *CApath* path is relative to *chroot* directory if specified.

**CAfile** = certfile
: 
  Certificate Authority file
  
  This file contains multiple CA certificates, used with the *verify* .

**cert** = pemfile
: 
  certificate chain PEM file name
  
  A PEM is always needed in server mode. Specifying this flag in client mode will use this certificate chain as a client side certificate chain. Using client side certs is optional. The certificates must be in PEM format and must be sorted starting with the certificate to the highest level (root CA ).

**ciphers** = cipherlist
: 
  Select permitted SSL ciphers
  
  A colon delimited list of the ciphers to allow in the SSL connection. For example DES-CBC3-SHA:IDEA-CBC-MD5

**client** = yes | no
: 
  client mode (remote service uses SSL )
  
  default: no (server mode)

**connect** = [host:]port
: 
  connect to a remote host:port
  
  If no host is specified, the host defaults to localhost.
  
  Multiple **connect** options are allowed in a single service section.
  
  If host resolves to multiple addresses and/or if multiple **connect** options are specified, then the remote address is chosen using a round-robin algorithm.

**CRLpath** = directory
: 
  Certificate Revocation Lists directory
  
  This is the directory in which **stunnel** will look for CRLs when using the *verify* . Note that the CRLs in this directory should be named XXXXXXXX .0 where XXXXXXXX is the hash value of the CRL .
  
  *CRLpath* path is relative to *chroot* directory if specified.

**CRLfile** = certfile
: 
  Certificate Revocation Lists file
  
  This file contains multiple CRLs, used with the *verify* .

**delay** = yes | no
: delay DNS lookup for 'connect' option

**engineNum** = engine number
: 
  select engine number to read private key
  
  The engines are numbered starting from 1.

**exec** = executable_path (Unix only)
: 
  execute local inetd-type program
  
  *exec* path is relative to *chroot* directory if specified.

**execargs** = $0 $1 $2 ... (Unix only)
: 
  arguments for *exec* including program name ($0)
  
  Quoting is currently not supported. Arguments are separated with arbitrary number of whitespaces.

**failover** = rr | prio
: 
  Failover strategy for multiple "connect" targets.
  
  ```
  rr (round robin) - fair load distribution
  prio (priority) - use the order specified in config file
  ```
  
  default: rr

**ident** = username
: use IDENT ( RFC 1413) username checking

**key** = keyfile
: 
  private key for certificate specified with *cert* option
  
  Private key is needed to authenticate certificate owner. Since this file should be kept secret it should only be readable to its owner. On Unix systems you can use the following command:
  
  ```
  chmod 600 keyfile
  ```
  
  default: value of *cert* option

**local** = host
: IP of the outgoing interface is used as source for remote connections. Use this option to bind a static local IP address, instead.

**OCSP** = url
: select OCSP server for certificate verification

**OCSPflag** = flag
: 
  specify OCSP server flag
  
  Several *OCSPflag* can be used to specify multiple flags.
  
  currently supported flags: NOCERTS , NOINTERN NOSIGS , NOCHAIN , NOVERIFY , NOEXPLICIT , NOCASIGN , NODELEGATED , NOCHECKS , TRUSTOTHER , RESPID_KEY , NOTIME

**options** = SSL_options
: 
  OpenSSL library options
  
  The parameter is the OpenSSL option name as described in the ***SSL_CTX_set_options** (3ssl)* manual, but without *SSL_OP_* prefix. Several *options* can be used to specify multiple options.
  
  For example for compatibility with erroneous Eudora SSL implementation the following option can be used:
  
  ```
  options = DONT_INSERT_EMPTY_FRAGMENTS
  ```

**protocol** = proto
: 
  application protocol to negotiate SSL
  
  currently supported: cifs, connect, imap, nntp, pop3, smtp, pgsql

**protocolAuthentication** = auth_type
: 
  authentication type for protocol negotiations
  
  currently supported: basic, NTLM
  
  Currently authentication type only applies to 'connect' protocol.
  
  default: basic

**protocolHost** = host:port
: destination address for protocol negotiations

**protocolPassword** = password
: password for protocol negotiations

**protocolUsername** = username
: username for protocol negotiations

**pty** = yes | no (Unix only)
: allocate pseudo terminal for 'exec' option

**retry** = yes | no (Unix only)
: 
  reconnect a connect+exec section after it's disconnected
  
  default: no

**session** = timeout
: session cache timeout

**sessiond** = host:port
: address of sessiond SSL cache server

**sslVersion** = version
: 
  select version of SSL protocol
  
  Allowed options: all, SSLv2, SSLv3, TLSv1

**stack** = bytes (except for FORK model)
: thread stack size

**TIMEOUTbusy** = seconds
: time to wait for expected data

**TIMEOUTclose** = seconds
: time to wait for close_notify (set to 0 for buggy MSIE )

**TIMEOUTconnect** = seconds
: time to wait to connect a remote host

**TIMEOUTidle** = seconds
: time to keep an idle connection

**transparent** = yes | no (Unix only)
: 
  transparent proxy mode
  
  Re-write address to appear as if wrapped daemon is connecting from the SSL client machine instead of the machine running **stunnel** .
  
  This option is currently available in:
  
  ```
  remote mode (I<connect> option) on Linux >=2.6.28
  remote mode (I<connect> option) 2.2.x
  local mode (I<exec> option)
  ```
  
  **Remote mode** (either 2.2.x and >=2.6.28) requires stunnel to be executed as root. **setuid** option will also break this functionality.
  
  **Linux >=2.6.28** requires the following setup for iptables and routing (possibly in /etc/rc.local or equivalent file):
  
  ```
  iptables -t mangle -N DIVERT
  iptables -t mangle -A PREROUTING -p tcp -m socket -j DIVERT
  iptables -t mangle -A DIVERT -j MARK --set-mark 1
  iptables -t mangle -A DIVERT -j ACCEPT
  ip rule add fwmark 1 lookup 100
  ip route add local 0.0.0.0/0 dev lo table 100
  ```
  
  **Linux 2.2.x** requires kernel to be compiled with *transparent proxy* option. Connected service must be installed on a separate host. Routing towards the clients has to go through the stunnel box.
  
  **Local mode** works by LD_PRELOADing env.so shared library.

**verify** = level
: 
  verify peer certificate
  
  ```
  level 1 - verify peer certificate if present
  level 2 - verify peer certificate
  level 3 - verify peer with locally installed certificate
  default - no verify
  ```
  
  It is important to understand, that this option was solely designed for access control and not for authorization. Specifically for level 2 every non-revoked certificate is accepted regardless of its Common Name. For this reason a dedicated CA should be used with level 2, and not a generic CA commonly used for webservers. Level 3 is preferred for point-to-point connections.

## Return Value

**stunnel** returns zero on success, non-zero on error.

## Examples

In order to provide SSL encapsulation to your local *imapd* service, use

```
[imapd]
accept = 993
exec = /usr/sbin/imapd
execargs = imapd
```

If you want to provide tunneling to your *pppd* daemon on port 2020, use something like

```
[vpn]
accept = 2020
exec = /usr/sbin/pppd
execargs = pppd local
pty = yes
```

If you want to use **stunnel** in *inetd* mode to launch your imapd process, you'd use this *stunnel.conf* . Note there must be no *[service_name]* section.

```
exec = /usr/sbin/imapd
execargs = imapd
```

Here is an example of advanced engine configuration to read private key from an OpenSC engine

```
engine=dynamic
engineCtrl=SO_PATH:/usr/lib/opensc/engine_pkcs11.so
engineCtrl=ID:pkcs11
engineCtrl=LIST_ADD:1
engineCtrl=LOAD
engineCtrl=MODULE_PATH:/usr/lib/pkcs11/opensc-pkcs11.so
engineCtrl=INIT

[service]
engineNum=1
key=id_45
```

## Files

*stunnel.conf*

: **stunnel** configuration file

*stunnel.pem*
: **stunnel** certificate and private key

## Bugs

Option *execargs* does not support quoting.

## Restrictions

**stunnel** cannot be used for the FTP daemon because of the nature of the FTP protocol which utilizes multiple ports for data transfers. There are available SSL enabled versions of FTP and telnet daemons, however.

## Notes

**INETD MODE**

The most common use of **stunnel** is to listen on a network port and establish communication with either a new port via the connect option, or a new program via the *exec* option. However there is a special case when you wish to have some other program accept incoming connections and launch **stunnel** , for example with *inetd* , *xinetd* , or *tcpserver* .

For example, if you have the following line in *inetd.conf* :

```
imaps stream tcp nowait root /usr/bin/stunnel stunnel /etc/stunnel/imaps.conf
```

In these cases, the *inetd* -style program is responsible for binding a network socket ( *imaps* above) and handing it to **stunnel** when a connection is received. Thus you do not want **stunnel** to have any *accept* option. All the *Service Level Options* should be placed in the global options section, and no *[service_name]* section will be present. See the *EXAMPLES* section for example configurations.

**CERTIFICATES**

Each SSL enabled daemon needs to present a valid X.509 certificate to the peer. It also needs a private key to decrypt the incoming data. The easiest way to obtain a certificate and a key is to generate them with the free *OpenSSL* package. You can find more information on certificates generation on pages listed below.

The order of contents of the *.pem* file is important. It should contain the unencrypted private key first, then a signed certificate (not certificate request). There should be also empty lines after certificate and private key. Plaintext certificate information appended on the top of generated certificate should be discarded. So the file should look like this:

```
-----BEGIN RSA PRIVATE KEY-----
[encoded key]
-----END RSA PRIVATE KEY-----
[empty line]
-----BEGIN CERTIFICATE-----
[encoded certificate]
-----END CERTIFICATE-----
[empty line]
```

**RANDOMNESS**

**stunnel** needs to seed the PRNG (pseudo random number generator) in order for SSL to use good randomness. The following sources are loaded in order until sufficient random data has been gathered:
• The file specified with the *RNDfile* flag.

• The file specified by the RANDFILE environment variable, if set.

• The file .rnd in your home directory, if RANDFILE not set.

• The file specified with '--with-random' at compile time.

• The contents of the screen if running on Windows.

• The egd socket specified with the *EGD* flag.

• The egd socket specified with '--with-egd-sock' at compile time.

• The /dev/urandom device.
With recent (>=OpenSSL 0.9.5a) version of SSL it will stop loading random data automatically when sufficient entropy has been gathered. With previous versions it will continue to gather from all the above sources since no SSL function exists to tell when enough data is available.

Note that on Windows machines that do not have console user interaction (mouse movements, creating windows, etc) the screen contents are not variable enough to be sufficient, and you should provide a random file for use with the *RNDfile* flag.

Note that the file specified with the *RNDfile* flag should contain random data -- that means it should contain different information each time **stunnel** is run. This is handled automatically unless the *RNDoverwrite* flag is used. If you wish to update this file manually, the *openssl rand* command in recent versions of OpenSSL, would be useful.

One important note -- if /dev/urandom is available, OpenSSL has a habit of seeding the PRNG with it even when checking the random state, so on systems with /dev/urandom you're likely to use it even though it's listed at the very bottom of the list above. This isn't **stunnel's** behaviour, it's OpenSSLs.

## See Also

**[tcpd](https://linux.die.net/man/8/tcpd)** (8)

: access control facility for internet services

**inetd** (8)
: internet 'super-server'

[http://stunnel.mirt.net/](http://stunnel.mirt.net/)
: **stunnel** homepage

[http://www.stunnel.org/](http://www.stunnel.org/)
: **stunnel** Frequently Asked Questions

[http://www.openssl.org/](http://www.openssl.org/)
: OpenSSL project website

## Author

Michal Trojnara

: < *[Michal.Trojnara@mirt.net](mailto:Michal.Trojnara@mirt.net)* >

## Referenced By

**[stunnel_selinux](https://linux.die.net/man/8/stunnel_selinux)** (8), **[x11vnc](https://linux.die.net/man/1/x11vnc)** (1)