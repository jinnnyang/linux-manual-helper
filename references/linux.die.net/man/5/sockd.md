---
title: "sockd.conf(5): Dante server config file syntax - Linux man page"
source: "https://linux.die.net/man/5/sockd.conf"
---

# sockd.conf(5) - Linux man page

## Name

sockd.conf - **Dante** server configuration file syntax

## Description

The configuration file for the **Dante** server controls both access controls and logging. It is divided into three parts; server settings, rules, and routes.

Note that server settings **must** come before rules and routes.

A line can be commented using the standard comment character **#** .

## Server Settings

# 无法访问此网站

**googleads.g.doubleclick.net** 意外终止了连接。

请试试以下办法：

- 检查网络连接
- [检查代理服务器和防火墙](https://linux.die.net/man/5/sockd.conf#buttons)

ERR_CONNECTION_CLOSED  重新加载   详情  请检查您的互联网连接是否正常 请检查所有网线是否都已连好，然后重新启动您可能正在使用的任何路由器、调制解调器或其他网络设备。  在防火墙或防病毒设置部分设为允许 Chrome 访问网络。 如果它已在可访问网络的程序列表中，请尝试将它从该列表中移除，然后重新添加到其中。  如果您使用代理服务器… 依次前往 Chrome 菜单 >“设置”>“系统”>“打开您计算机的代理设置”>“网络和 Internet”>“代理”，然后取消选择“自动检测设置”。   **googleads.g.doubleclick.net** 意外终止了连接。 ![](data:image/png;base64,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) ![](data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAACY4AAADCCAMAAADT9DSoAAAANlBMVEUAAADa2tr/////9/e5ubn39/dTU1P29vbv7+/+/v74+Pjw8PD///9ZWVlfX1/z8/P5+fn///9RgilMAAAAEnRSTlMA///////////////2////9gn80juWAAAR/UlEQVR4AezdAW+jOBPG8QcgVPv9P+xqHQPvu9nrTWWd1enNuY7D/ydpS+gwdqRq44yN0WUBAAAAAAAA06u/sVPPbZZ0/Ie5LNvIEWbRu11msCsK7duYZM4OcaWzf1+rVk13fbTpj1SctXMWZJHluSLYTmxlUBlVxJlkZz/py2a/txeV/o1qls9B3q55/TALAAAAHa16KeU340nT4+gKZq36LesYPMIsWmR2mbGuqGvZxqkrOsct+wNgOAYA2Gy6bysmEo3N/71HKhWzg+W1haTCZqdr06Blu5tSvS/GpLIhAAzHmsxMWyWsqJA980zxKinb+4zWxh4Zs46RIyoVosWqRGNcYRGOrJE2zCTjjzsD+SwysJLTFXdaRCjf+DA7P74yeTvmrdtUKCTWjr2uaZIAoHR7k5a3H+oLANZX+W4zdf4WjFmHP+IyrM616/ucQ+S1nFO3FWTn/r6Gsbi50Sb+3l+aykxk5Q5Mu9xstTshK20UL5MAMBwbzsmyXgCF22yD5OVx/EthAMBw7NSobP1Yh2qV7X4WyjF/shLMIio5Xrw2tsTrY/3XjQXiLPYMxFktLZ7v3O04azRYA/+z9stL3s0Zk/ibHkqvqUwA2Opzl9ock5B2J2Qtn50t5ky38txW6R8AhmM9xt4w/mrVnyMpB3I8MjyOKyyimqO9+r2O16sRswdZtv+HNN01KGRJK/1tmfdhbZ4Xq67AtoS11wDwcLsLAK49HEvhqvrU9O7Po2HudpVAq0Udn0bocfQ4DuRo0NOB7nXsULPrsG7s9MUZ/zouTV3Wj0lZq6Z7juyclFQe1yYh7ZxxXJvKBJvsd+XvTbKTQHxtc+u8WPXyJp3Fh8kkAAAAhmMxzu/G/WHWccF7HesWazVYswOw0l/L++zAvmP1Oy0BoLr5a8WmIsC9lasdBVgeE8sMgOHYFl4nczZ7lqRsPVez3Nle2/qxXrvhN8hh903CqmB7uGYX3x/sDOdzaLj/2BTNB8Ahf1NerNz+DgAAwHCs/Vox9hdr2Yp/tzFqYw1XrZ1C9KmYSdrKab+tOh+42XXldqxJFf8Q95VrN5lUucuzov4+gP5r3TDrwqb/E4BLur39KI57AYCVfccra7v65Lb1Y4HqU7O9wQbdocvqUezcD3PuR3HcCwCsTGEAYDf+v4+TCkn1M/Wz9d8l/7X1vvj7l+wAAMMxoMeu+vErAhW45nVB92O/JpXOxndVtr+78tTkiiu/fFlctnqvHXcBAOtYS/incq/9oNPyALic27xrmeef6goAVqFc21Vfy9Uot+ptXozVf/y76nuvWKox8Tbsmn2op23i3MW+eAAYjn11YuOsTlUAgN9ttoHt8jj+JQBgOAb+GOKrvLr0yiIWixngaZvUxd5lgf3jyQuGYw5n5RwANH1wW3LHOyNT5WUtvpBav6n2/dwcwR0BDMfy06wb8++XewRzG9aPlfWfwBUXqEpNMqczTq3j2t9dGYg7Ncnisuw/wOkuAGBX/n4A4CYAoDrWFQ5lrboiIGvVdM/Vebq6Mn6TNt+F23u8U1JU8aasqzGBftb7M38y7zA7P86y5SBvPG+p2dxNojoGADyzEsD4qI41GtP3Xze2+r8jxHPHOXKuofqY5aAcG9+hHzyzEgBWCQB4ZmVgpvLr85VXAYDhGLIOzZ9G/HbYfWYNWrFVOtdQ26F/0TMBz6x81uei5Opv6x9buVNe8to3jOSIKSXnWqpDDURaZe0YAAAA1bEOY++ee56tzv3Bao5GuQ9X1coTYfnmSt9irVj+rPUCxVnboZ/a2MjKzV0796RDZ+wO0Jb93AQ8S93p6NVqJR4AAACsHUO80neEIoqVYYEcplihVrRyHfv7g6u1qwTAPbNScXTIS94WNVCbI5r/dSXpGKjVSwKA2zz/tJ8f+efp3GFFZn/+pJbqPazP2Mb7WSYHsI783cYh3F52rvEyJlv+JrmPatQh442o1caiOcor5korPSxda2O2O1m3XrHzmP18QQBm5+gjW2yHVg+75noAYHuTljfpJgBogclKnjdpEcH1Z/5W1kArr10bszrYx9rY0nV3MuS//p3u2b+Va8mCt6EfzFefq03tp0TTp/eUe+cRskrkbZ+3vvfY5pyyTs62Z2ef7QqvDq0yHAOA2ywbHD+OfwnAeKiOdRh793C41niZLHO0zN20PmYttG/le+0d60+7ngfO3Y6zXheA1RmTu7Vq8QAAm698IpvKHsbfVHJflVr2s5yvBBg0Yli2m5cjonUr6wB/XFYfu3Kf8PHvebqrK8SrBtnieuUlb7F+bHMuo9yaDVdW/7vo1SrPrASA25setrcf6gkA1qG+2wzA1sDF16a5cjt2LLGIAFcrSXN9z31qUdW9+JcufcK5T/f1URs7/LNs9cjUOD4itbwqBdImXRpAdQwAbvbzdQFg7RhgtTHqY7YXf3muR5+Qle0nhv94yn3ykjf+2LD4vFn8HXdvdVZHAAAAWIf5bjOALHPE9zYL5u4vh3q7fH4ucMVejVia18aWyrn9S704JU36Y9LpijPt4zzOb42bKnFdAQDVMQC46YUBoDoGHFKz2tiuXYvnCosvrrcIRxvOVmL2IqPvnfyPvXvRkRMHogAKYdT//70ImH3WitHGkTXuCpQ4Z59NsD2iETE3hWGEujHXG/2m9zvwNH9HJVfVUaVjAADSsYajaJ1YOEbfjdl9fNinPWf/Rpv+BG6ZxsnGAOqTjgEASMcgaTWwSIiiRXo2tvf/VL85FYynHP/5d//TlfEsZv7TlXlPS86eqqyv9Yx5hX7123j3pPox6RgAgHRsfO5dp27suKx2Tj62T3tfi9hvMBv7yzJeaZZSMQfEFVm/tfpdJ6RjAABqx9pzb+Rj/VlXTz7WNjBGo0Xs+159Kd+sMqqrygz1Y/pVP7ZdOKp0rD4AQDqmfkySl+1Xb27ce1sM2L+R2oX0fOyNT0PO0+d4f5e9q3J+c38AascAAKRjcL98bBlokZnaLZ0VcNlA/dim39x+k+rH1t9WP7Y1JjsfP9nnuHTUS9MxAAA+Kt3btHGcjuRRd48Cqd1ym7xutN4rnsQc70/dGIDaMQAA6RjXO4rv8YAV1GLbafvy5vX258QkaE5LmGYrjvVSP9ZR8aPf/H5H6sfWod/jfnyjkuvoXGfs2lEvTccAAPi4yb2NNcd4bGYW2VjV+rHoR90YcK3ty+RmKzCqdAwAQO0YyMf2+He4dQXZnNDrrGqshfgzlsbnGv3+4+O/7du/KcjxvX6jz5sfh6gfa30e89E4CltqzXLre/1VJnZIxwAApGO9c+8CDnVjpK1ftk/vE8nV3L9fO0vr769dQfbGGq9ZzRhYmatz/f5zivbP5yNv1NAY9XnpGACAdOz1zRX3X+Nvt4JC9sjGUkXqVZOqMSLnCNtPntk/7t9vvPXw5Bh6X2OkL9cfhz5rZv3YBSsfnEfarMoPACAd60yxeubea5H7NKjh86r9CvysQPm8tMN2bnfNqNIxAABPVgJAQr1OjX4/T/0eb8yFtvPnAsdhzVsF/7K6sZF3TkrHAACkY9mzVwCA4zajSscAAKRjr1MqBgDjq0wd7W236neOVdmz0pcCxyFmAmt72+BR+NH+SZPPw17SMQAA6dga8723zr1hmfb6LULiGPkAkI4BAEjH8r0e+75KCdjS+JW/tu+XtAjtFpliDHiarbGtQL95ChyHtXNblaO9SccAAKRjnV4x/33b3HudeJjIgRrJ1f7PP/kt+jO7aDFc4dU/BgBqxwAAeJt5gjK1Y/uFLZZGiz1anPbaT59O+8W48SuxtWsMAJ6SjgEA4MlKiDqp9pOF+S36K8rO2/f/fQr7lxH209beMQB4cjoGAACwLAVaJIwQbQB4djoGAAAAAAAAYN0xAF5eYEKVM9AZq3YMAEA6BkBCMrF+/XBPOAOdsdIxAADpGAAJNTtrM3qA689AZ6x0DABAOgZAfs1OO4CAa85AZ2zJdAwAgDmmqABU0C7R6WzabgwJZ+D62JNuvWM6BgCA2jEAz8M9sY4H1I4BACAdA+DVX+UCSMcAAKRj+dULNb0S7iQd1fzvBN+d65Wj6jsh/7uTjgEAlDRXmre/prVnteACqxknHIPe1mWOSv5Ryr9H7x+x8qhxtON7zP8ZXK9cr1yv8rleqR0DAFA7RlWvafVzXHt/XOn4q+bBdcL1yvXKk5UAAMzJM92EWXx+zUh+bUD+/D7vT9VlKfXvbOURrleuV2RwvZKOAQAUNZ/v3HJmuu3+3ZlTt0agfX6Pn2PuctvHz/WK+3K9cr2SjgEAAAAAAADFzN6R3vZHe3ew27YORGH4DDHLbu77P2Q3WQ40FygCI0xpj0xJjST8H9A2qugTZ3cwZqiFnDoHAACwdwwAAODKXLfW5JoXWoocci4NAACmYwAAALDVjW3RvD7n3LOxTmghp8jZBgAAeF2guotlvoi5FG/mNDaXAwCAu7OXXcjVianG0/rmF0Vz2q2ONbm2C4mcA+djAADA325CbZkpY95/x1iT80u2pjdm9/WHAAAArsTfH0s1LW+VMY/ht40ipypjD6b88vUvCtkNAABAHWvdrXKwVW8a2zhos+J26qIAAAC8no3ND8ia5FXO7GysY8przscAAAD87RLlkqIcbNWlztcO2kyd+w3IUiYAAMAxsA9t7oWH5dj5Hr6ZqdPKvPjPCAAAdaxNvnJ82zfnmFYyXVdSfgAAoI51166Ce9WjmtzrmDrHtJpduj9lMh8DAIA6doCIuthdj+3byEwAAIA6Nr4salSrY2vxcrHtVWvysz9lKk80I2M+BgAA2pEvdp/rdfuPmVKZn/0idaIOBQAA4IPTJ0r1Ute5WI5bW6pn6+N6OZWjHJ54kXM5gyQpD83ZDgAA+GjcFa512vJ6bBYbc2xw0qu96BCWawpUms4CAADA9c+EXCOuUMW0leV+J7IORm2zOT2bzxm98vic7QAAgI9OuQg9xMxYq41K2CPMV+dY96/likck5Yo+ZtqP6cQAAADTMX+0se8Nz3+w8aRtmo+lCrM5tuf7sR/LmQcAAHWsPa5C8r45DVtUjMdaTUNdMYuvWa4Y5di3NmB5umdXmgAAALbxw1MfTS4e3ev9KVnxO4wm5VSHsj56fi+aTedIUvYJNpUz/g1I2zXnwgAAYCu/y0cb+KN4DynZ3qOvNAEAAJy6jnkMplcuhULyvlK9Fl9iunj/8nFoEZKy2btjtttRZnbOTz3tTDkAAKDQdCh3H5Q+7xb4P+wHZ2tQAAAA7Vkzi/j7KUfuLwPGORqK+BbbqrqTuU9JMqVuzexUOQAAoOA/EuqhCXm/z/IYtAEAAK+fR7mNK/bpY3Qf9o0BAMDescO4CwAAgOnYYfzJ8ysBAADQDhhYub4JjQEAAKDpXwgVKGwAAIA6pkV/iXhy+epVS0TUc7Y6JzUjBQAAwHTM9U0MLwEAAOAvb8W65YWQFN5fO8dWAAAArOlX8VgSmtX1uvDYv3elAAAAOOjitZB3Ba8TAgAAoI5paeGDI/VDz4S0qDfOiaJzjXPS9LacX9Aj504AAGA65uM2BgAAAO/HWk/vx7i7LRpZWl3JipxuPJard46lnjOlaqYCOVcAAADTseiDn3Q6to4BAAD4eEhVKdYvbZ+ctPe2NOXW+Y+pRg4AANiTPzvXohQ80BIAAGA71wZL/XHlfM6EVMW0ATkAAOD4OrY0heT1nq8Ytagu57uYaWNpk20MAACAgy5CXnw3AAAA+MpN+F4OtYqcGGZElZPGcAwAANxaG5WsUCGiaFGj214sHEvaGAAAuLU2u69+WbEg9CkihqUuVuQkbQwAANyZj3pUi683Qp2o21iXUy0qpYw2BgAAbsunTnFdVOtzXPHWtrEP/ZKt3kCWekh9CAAA4Dr8WY8KSfJ+UbxsY0Wv876J+Ts5aYzGAADA7RT769suh7YuiienX0SV08/HZHUZYzZ2DwAAUMeKQrZoqMgJySVFP2KrC9modHnIpc+/eh8CAAC4Fi+24v8Rk2WsL3bR/+e8ePwBAAC4PFOpTRSoI3P+0x+/VWpybRNaTpfTpFO9HwAAsI2rtGjCgTm/BQAAcB+mW2vy7bOfk+U0STrZzwUAAOY1ATgnAADTMfrmcracLuEs7wcAADAdAwAAuLD/AQPLUxmjjeldAAAAAElFTkSuQmCC)

The server settings control the generic behaviour of the server. Each keyword is separated from it's value by a **':'** character.

**child.maxidle**
: 
  Maintains a rough maximum on how many children of each type can remain idle waiting for clients. This is used to reduce the amount of idle processes after a "client burst" has passed. The default is **yes** (maintain a maximum on how many processes can be idle), which is the recommended value for optimal resource usage.
  
  It can be set to **no** if it is desirable to never shut down idle processes. This can be used if client bursts are frequent and it is important to serve them as fast as possible, with no delay waiting for new server processes to be created, or to see how many processes were used to handle the peak load.

**clientmethod**
: 
  A list of acceptable authentication methods for client-rules, in order of preference. It is thus important that you specify these in the correct order, normally with the more secure methods first.
  
  These are the authentication methods that can be checked before the socks-negotiation has completed.
  
  Supported values are **none** , **gssapi** , **rfc931** and **pam** . For all methods, except **gssapi** , that means the authentication will be based on solely on the IP-address of the client, possibly in combination with a **rfc931** ("ident") lookup.
  
  Any credentials provided during this pass will also be available for use in later socks-rules, when the socks-request from the client is evaluated.
  
  The default value is all methods that may be necessary for the later socks-based authentication, as specified in the socks-method line. Normally you should not need to set this variable.

**compatibility**
: 
  With the **sameport** keyword, the server attempts to use the same port on the server's external side as the client used on the server's internal side. This is normally the default, but when this option is given it will be done with privileged ports also.
  
  The **draft-5.05** keyword will enable usage of parts of the socks v5-05 draft. The only feature from this draft that **Dante** supports is the "USECLIENTSPORT" extension. Note that there is a conflicting interpretation of this extension, so enabling it might prevent clients using the conflicting interpretation from working correctly. This only affects UDP.

**debug**

Print debug info to the logs. The value sets the debug level.
**errorlog**
: 
  This value can be set to receive only error-related logoutput. Note that this does not include client-specific errors, but only more serious "global" errors.
  
  The possible values are the same as for the **logoutput** keyword mentioned below.
  
  The intent is to have a special place that only serious errors are logged so that they can discovered quickly. The default is to not have any special place to log errors.

**external**
: The address to be used for outgoing connections. The address given may be either a IP address or an interface name. Can be given multiple times for different addresses.

**external.rotation**
: 
  If more than one external address is given, this governs which of the given addresses is selected as the source address for a given outgoing connections/packet. Note that regardless of what sort of external rotation you use, all addresses you want to choose from must be listed via the **external** keyword first.
  
  Valid values are **none** (the default), **route** , and **same-same** .
  
  **none** indicates the first address on the list of external addresses should be used.
  
  **route** indicates the kernels routing table should be consulted to find out what the source address for a given destination will be, and might require you to set **user.privileged** to **root** . Note that **route** might create problems for ftp-clients using active ftp if the **Dante** bind extension is enabled for the ftp-client.
  
  **same-same** indicates the source address for a given destination should be the same address as the **Dante** server accepted the client's connection on.

**internal**
: The internal addresses. Connections will only be accepted on these addresses. The address given may be either a IP address or an interface name.

**libwrap.hosts_access**
: If the server is compiled with libwrap support, determines whether the **hosts_access()** function should be used for access control. When enabled by setting this value to **yes** , the libwrap library determines if TCP connections or UDP packets should be immediately dropped or not, typically by consulting **/etc/hosts.allow** and **/etc/hosts.deny** . These checks are applied to all traffic, before the rule processing starts. The default value is **no** (disabled).

**logoutput**
: This value controls where the server sends logoutput. It can be set to **syslog** [/ **facility** ], **stdout** , **stderr** , a filename, or a combination. The default is nowhere. Note that if **errorlog** is also set, there will be a overlap between what is logged there (errors only), and what will be logged here (errors, and everything else).

**method**

A list of acceptable authentication methods for socks-rules, in order of preference. It is thus important that you specify these in the correct order, normally with the more secure methods first.
Supported values are **bsdauth** , **gssapi** , **none** , **pam** , **rfc931** , and **username** ,

The default is no methods, which means all socks-requests will be blocked. If a method is not set in this list it will never be selected.

See the section on methods for an explanation of the different methods and their meaning.
**socket**

This keyword allows you to configure a few low-level socket options that relate to the socket buffers the **Dante** server will use when communicating with clients and target hosts. Note that these buffers will normally use kernel memory and the kernel may or may not honour the **Dante** server's request.
Normally there should be no need to set these values, and the default values should suffice.

The keywords you can set are **socket.recvbuf.udp** , **socket.sendbuf.udp** , **socket.recvbuf.tcp** , **socket.sendbuf.tcp** .

These control what socket buffersize the **Dante** server will ask the kernel to use for the sockets. The numeric argument given to the keyword indicates the size of the socket buffer in bytes. You can set different values depending on the protocol ( **tcp** or **udp** ), and on whether it is for receiving ( **recvbuf** ) or sending ( **sendbuf** ) data.
**srchost**
: 
  This keyword allows you to configure a few options that relate to the srchost, i.e., the host the **Dante** server accepts the connections from.
  
  With the **nodnsmismatch** keyword, the server will not accept connections from addresses having a mismatch between DNS IP address and hostname. Default is to accept them.
  
  With the **nodnsunknown** keyword, the server will not accept connections from addresses without a DNS record. Default is to accept them.
  
  With the **checkreplyauth** keyword, the server will check that the authentication on bind-replies and udp-replies matches that which is set in the rule and global method. Normally, authentication is not desired on these replies, as they are replies sent to the socks-clients, from non-socks clients, and thus only a limited set of authentication methods are possible. These methods are the methods not involving the socks protocol; **rfc931** and **pam** (using only the ipaddress and portnumber). Default is not to check the authentication on replies.

**timeout.connect**
: The number of seconds the server will wait for a connect initiated on behalf of the socks-client to complete. The default is 30. Setting it to 0 will use the systems default.

**timeout.io**
: 
  The number of seconds an established connection can be idle. The default is 86400 (24 hours). Set it to 0 for forever. See also the "-n" option in the **[sockd](https://linux.die.net/man/8/sockd)** (8) manpage.
  
  Individual timeouts can be set for TCP and UDP by suffixing io with ".<protocolname>", i.e. **timeout.io.tcp** or **timeout.io.udp** .
  
  Individual timeouts can also be set within rules, using the same syntax. The timeout set in the rule will then override the default timeouts for clients matching the rule.

**timeout.negotiate**
: The number of seconds a client can spend negotiating with the **Dante** server for a socks session before **Dante** will close the connection to the client. The default is 30. Set it to 0 for forever, though that is strongly discouraged.

**timeout.tcp_fin_wait**
: The timeout for the equivalent of TCP's FIN-WAIT-2. The default is 0, which means use the systems default (normally, no timeout).

**udp.connectdst**
: 
  Enables or disables whether the server should attempt connecting UDP sockets to the destination. Valid values are **yes** and **no** .
  
  The default is **yes** , which improves UDP performance, but may not be compatible with some UDP-based application protocols as it means the server can only receive packets from the destination address.

**Userids**
: On platforms providing a privilege-model supported by **Dante** , the **Dante** server does not use userid-switching via the **[seteuid](https://linux.die.net/man/2/seteuid)** (2) system call. On other platforms, it is prudent to set the userid to be used by the **Dante** server to appropriate values. The **Dante** server can use two different userids, or three if compiled with libwrap support. They are as follows:

**user.privileged**
: 
  Username which will be used for doing privileged operations. If you need special privileges to read the sockd.conf file or to write the sockd.pid file (you can create it manually before starting sockd), have anything in your configuration that requires binding privileged TCP/UDP ports (ports below 1024), or use some sort of password-based authentication, this probably needs to be set to root.
  
  If not, you can probably set it to the same value as **user.unprivileged** .

**user.unprivileged**
: User which the server runs as most of the time. This should be an id with as little privileges as possible. It is recommended that a separate sockd userid is created for this.

**user.libwrap**
: User used to execute libwrap commands. Normally this should be the same as **user.unprivileged**

## Modules

The following modules are supported by **Dante** . Modules are purchased separately from Inferno Nettverk A/S and may add extra functionality that is not needed by most users. See the **Dante** homepage for more information.

**bandwidth**
: The **bandwidth** module gives you control over how much bandwidth the Dante server uses on behalf of different clients.

**redirect**
: The **redirect** module gives you control over what addresses the server will use on behalf of the clients, aswell as allowing you to redirect client requests to a different addresses.

**session**
: The **session** module gives you control over the number of sessions that can be created by different socks users.

## Authentication Methods

The **Dante** server supports the following authentication methods. Some installations of **Dante** may support only a subset of these.

**none**

This method requires no form of authentication.
**username**
: This method requires the client to provide a username and password. This must match the username and password given in the system password file.

**gssapi**

This method requires the setup of a Kerberos environment and can provide strong encryption and authentication.

**rfc931**

This method requires the client host to provide a rfc931 ("ident") reply for the connecting client. This must match a username given in the system password file.

**pam**

This method requires the available client data to match against the pam database.
**bsdauth**
: This method requires the available client data to be verified by the BSD Authentication system.

## Addresses

Each address field can consist of a IP address (and where required, a netmask, separated from the IP address by a ' **/** ' sign), a hostname, a domainname (designated so by the leading ' **.** '), or an interface name. Each address can be followed by a optional **port** specifier.

## Rules

There are two sets of rules and they work at different levels. Rules prefixed with **client** are checked first and are used to see if the client is allowed to connect to the **Dante** server. We call them "client-rules".

It is recommended that these do not use hostnames but only IP addresses, both for security and performance reasons. These rules work at the TCP level.

The other rules, which we call "socks-rules" are a level higher and are checked after the client connection has been accepted by the client-rules. The socks-rules are used to evaluate the socks request that the client sends.

Both set of rules begin with a **pass** or **deny** keyword, but the client-rules have "client " in front of the **pass** / **deny** keyword. The **pass** / **deny** keyword determines whether connections matching the rule are to be passed through or be blocked.

Both the client-rules and the socks-rules also specify a **from** / **to** address pair which gives the addresses the rule will match.

In both contexts, **from** refers to the clients address, i.e., the address the client is connecting to the **Dante** server from. The **to** address however refers to different things depending on whether it is used in a client-rule or in a socks-rule.

In the client-rule context, **to** means the address the request is accepted on, i.e., a address the **Dante** server listens on.

In the socks-rule context, **to** means the client's destination address, as expressed in the client's socks request. I.e., the address the **Dante** server should connect to (for TCP sessions) or send packets to (for UDP session) on behalf of the client.

Both set of rules are evaluated on a "first match is best match" basis. That means, the first rule matched for a particular client or socks request is the rule that will be used.

In addition to the addresses there is a set of optional keywords which can be given. There are two forms of keywords; conditions and actions. For each rule, all conditions are checked and if they match the request, all actions are executed.

The list of condition keywords is: **clientcompatibility** , **command** , **from** , **group** , **method** , **protocol** , **proxyprotocol** , **to** , **user** .

The list of action keywords is: **bandwidth** , **libwrap** , **log** , **maxsessions** , **redirect** , **timeout.connect** , **timeout.negotiate** , **timeout.io** , **timeout.tcp_fin_wait** , and **udp.portrange** .

The format and content of the the keyword as used in client-rules or socks-rules is identical, but client-rules can contain only a subset of the keyword that socks-rules may contain.

: The contents of a **client-rule** can be:

**bandwidth**
: The clients matching this rule will all share the given amount of bandwidth, measured in bytes per second. Requires the bandwidth module.

**clientcompatibility**
: Enables certain options for compatibility with broken clients. Valid values are: **necgssapi** , for compatibility with clients implementing GSSAPI the NEC socks way.

**from**

The rule applies to requests coming from the address given as value.

**group**

The user must belong to one of the groups given as value.
Note that if gssapi-based authentication is used, the username as provided to the **Dante** server normally includes the Kerberos domain. The name must be listed on the same form here and in the system groupfile (usually /etc/passwd) if it is to be used.
**gssapi.enctype**
: Which encryption to enforce for GSSAPI-authenticated communication. Possible values are **clear** , **integrity** , or **confidentiality** . The default is to accept whatever the client offers.

**gssapi.keytab**
: Value for keytab to use. The default is "FILE:/etc/sockd.keytab".

**gssapi.servicename**
: Which servicename to use when involving GSSAPI. Default is "rcmd".

**libwrap**
: The server will pass the line to libwrap for execution.

**log**

Used to control logging. Accepted keywords are **connect** , **disconnect** , **data** , **error** and **iooperation** . The default is no logging.
**maxsessions**
: Limit the number of active sessions allowed by this rule to the given value. Requires the session module.

**method**

Require that the connection be "authenticated" using one of the given methods.
**pam.servicename**
: Which servicename to use when involving pam. Default is "sockd".

**port**

Parameter to **from** , **to** and **via** . Accepts the keywords **eq/=, neq/!=, ge/>=, le/<=, gt/>, lt/<** followed by a number. A portrange can also be given as "port <start #> - <end #>", which will match all port numbers within the range <start #> and <end #>.
The default is all ports.
**redirect**
: 
  The source and/or destination can be redirected using the **redirect** statement. Requires the redirect module.
  
  The syntax of the redirect statement is as follows:
  
  **redirect** from: **ADDRESS**
  
  See the redirect manual for detailed information.

**timeout.negotiate**
: See the global **timeout.negotiate** option.

**to**

The rule applies to requests going to the address given as value.

**user**

The user must match one of the names given as value. If no **user** value is given for a rule requiring usernames, the effect will be the same as listing every user in the password file.
Note that if gssapi-based authentication is used, the username as provided to the **Dante** server normally includes the Kerberos domain. The name must be listed on the same form here if it is to be used.
: The contents of a **socks-rule** can be:

**bandwidth**
: The clients matching this rule will all share the given amount of bandwidth, measured in bytes per second. Requires the bandwidth module.

**bsdauth.stylename**
: The name of the BSD authentication style to use. The default is to not specify a value, causing the default system style to be used.

**command**
: The rule applies to the given commands. Valid commands are **bind** , **bindreply** , **connect** , **udpassociate** and **udpreply** . Can be used instead of, or to complement, **protocol** . The default is all commands valid for the protocols allowed by the rule.

**from**

The rule applies to requests coming from the address given as value.

**group**

The user must belong to one of the groups given as value.
**libwrap**
: The server will pass the line to libwrap for execution.

**log**

Used to control logging. Accepted keywords are **connect** , **disconnect** , **data** and **iooperation** .
**maxsessions**
: Limit the number of active sessions allowed by this rule to the given value. Requires the session module.

**method**

Require that the connection be established using one of the given methods. **method** always refers to the source part of the rule. Valid values are the same as in the global **method** line.
**pam.servicename**
: What servicename to use when involving pam. Default is "sockd".

**port**

Parameter to **from** , **to** and **via** . Accepts the keywords **eq/=, neq/!=, ge/>=, le/<=, gt/>, lt/<** followed by a number. A portrange can also be given as "port <start #> - <end #>", which will match all port numbers within the range <start #> and <end #>.
The default is all ports.
**protocol**
: The rule applies to the given protocols. Valid values are **tcp** and **udp** . The default is all supported protocols that can apply to the given **commands** .

**proxyprotocol**
: The rule applies to requests using the given proxy protocol. Valid proxy protocols are **socks_v4** and **socks_v5** . The default is all supported proxy protocols.

**redirect**
: 
  The source and/or destination can be redirected using the **redirect** statement. Requires the redirect module.
  
  The syntax of the redirect statement is as follows:
  
  **redirect** from: **ADDRESS**
  
  **redirect** to: **ADDRESS**
  
  The semantics of **from** and **to** vary according to **command** . See the redirect manual for detailed information.

**timeout.connect**
: See the global **timeout.connect** option.

**timeout.io**
: See the global **timeout.io** option.

**timeout.tcp_fin_wait**
: See the global **timeout.tcp_fin_wait** option.

**to**

The rule applies to requests going to or using the address given as value. Note that the meaning of this address is affected by **command** .
**udp.portrange**
: The argument to this keyword is two portnumbers, separated by a dash ('-'). They specify the UDP port-range that will be used between the **socks-client** and the Dante-server for UDP packets. Note that this has no relation to the UDP port-range used between the Dante-server and external, non-socks, clients/servers.

**user**

The user must match one of the names given as value. If no **user** value is given for a rule requiring usernames, the effect will be the same as listing every user in the password file.

## Routes

The routes are specified with a **route** keyword. Inside a pair of parenthesis ({}) a set of keywords control the behavior of the route. See **[socks.conf](https://linux.die.net/man/5/socks.conf)** (5) for a description. This is used to perform so-called "server-chaining", where one socks-server connects to another socks-server further upstream.

Note that at present, server-chaining is only supported for the **connect** command. See **[socks.conf](https://linux.die.net/man/5/socks.conf)** (5) for more information about routes.

## Examples

See the example directory in the distribution.

## Files

```
/etc/sockd.conf    Dante  server configuration file.
/etc/passwd   file used when checking username/passwords.
```

## Authors

For inferno Nettverk A/S: Michael Shuldman Karl-Andre' Skevik

## See Also

**[sockd](https://linux.die.net/man/8/sockd)** (8), **[socks.conf](https://linux.die.net/man/5/socks.conf)** (5), **[hosts_access](https://linux.die.net/man/5/hosts_access)** (5) Information about new releases and other related issues can be found on the WWW home page: [http://www.inet.no/dante/](http://www.inet.no/dante/)

## Referenced By

**[socksify](https://linux.die.net/man/1/socksify)** (1)