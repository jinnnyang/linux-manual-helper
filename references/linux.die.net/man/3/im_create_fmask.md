---
title: im_create_fmask(3) - Linux man page
source: "https://linux.die.net/man/3/im_create_fmask"
---

# im_create_fmask(3) - Linux man page

## Name

im_create_fmask - create a frequency domain filter mask according to args

## Synopsis

**#include <vips/vips.h>**

int  
im_create_fmask( IMAGE *out, int xs, int ys, int type, double p1, ... )

## Description

# 无法访问此网站

**googleads.g.doubleclick.net** 意外终止了连接。

请试试以下办法：

- 检查网络连接
- [检查代理服务器和防火墙](https://linux.die.net/man/3/im_create_fmask#buttons)

ERR_CONNECTION_CLOSED  重新加载   详情  请检查您的互联网连接是否正常 请检查所有网线是否都已连好，然后重新启动您可能正在使用的任何路由器、调制解调器或其他网络设备。  在防火墙或防病毒设置部分设为允许 Chrome 访问网络。 如果它已在可访问网络的程序列表中，请尝试将它从该列表中移除，然后重新添加到其中。  如果您使用代理服务器… 依次前往 Chrome 菜单 >“设置”>“系统”>“打开您计算机的代理设置”>“网络和 Internet”>“代理”，然后取消选择“自动检测设置”。   **googleads.g.doubleclick.net** 意外终止了连接。 ![](data:image/png;base64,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) ![](data:image/png;base64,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) im_create_fmask() creates a float one band image mask. Sizes xs and ys must be powers of 2, and must be square. Non-square masks may be added in a future version.

There are 18 types of filter mask supported in this VIPS - they are listed below. For each type, you are expected to give the correct number of additional parameters. See the table.

-----------------------------------------------------------  
| Filter mask; type; num_args; parameters |  
-----------------------------------------------------------  
| Ideal high pass; 0; 1; fc |  
| Ideal low pass; 1; 1; fc |  
| Butterworth high pass; 2; 3; order, fc, ac |  
| Butterworth low pass; 3; 3; order, fc, ac |  
| Gaussian low pass; 4; 2; fc, ac |  
| Gaussian high pass; 5; 2; fc, ac |  
| |  
| Ideal ring pass; 6; 2; fc, width |  
| Ideal ring reject; 7; 2; fc, width |  
| Butterworth ring pass; 8; 4; order, fc, width, ac |  
| Butterworth ring reject; 9; 4; order, fc, width, ac |  
| Gaussian ring pass; 10; 3; fc, width, ac |  
| Gaussian ring reject; 11; 3; fc, width, ac |  
| |  
| Ideal band pass; 12; 3; fcx, fcy, r |  
| Ideal band reject; 13; 3; fcx, fcy, r |  
| Butterworth band pass; 14; 5; order, fcx, fcy, r, ac |  
| Butterworth band reject; 15; 5; order, fcx, fcy, r, ac |  
| Gaussian band pass; 16; 4; fcx, fcy, r, ac |  
| Gaussian band reject; 17; 4; fcx, fcy, r, ac |  
| |  
| fractal filter mask; 18; 1; fractal_dimension |  
-----------------------------------------------------------

All masks are created with the four quadrants rotated so the (0,0) dc component is at the top left corner of the image. In order to view a mask, the four quadrants must be rotated ( ***[im_rotquad](https://linux.die.net/man/3/im_rotquad)** (3)* ) and scaled ( ***[im_scale](https://linux.die.net/man/3/im_scale)** (3)* ). If the masks are used for filtering in the frequency domain, there is no need for rotation. Function ***[im_flt_imag_freq](https://linux.die.net/man/3/im_flt_imag_freq)** (3)* creates a mask and filter a square image in the frequency domain.

As a matter of convention the positive x axis is from left to right while the positive y axis is from top to bottom (on the image with the frequency (0,0) close to the centre i.e the four quadrants rotated). All produced filters are float images with the maximum value normalised to 1.0. Ideal and Butterworth filters are given in the book by Gonzalez and Wintz.

HIGH PASS - LOW PASS FILTER MASKS (flag: 0 to 5)

A high pass filter mask filters the low frequencies while allowing the high frequencies to get through. The reverse happens with a low pass filter mask. The transition is controlled by the frequency cutoff (fc). All masks are circularly symmetric and they are creating by duplicating one forth of them.

Ideal high pass/low pass (argno=1):

The variable fc determines the frequency cutoff which can be given either as percentage of the max spatial frequency (normalised by convention to 1.0) or in pixels. In the latter case it is assumed that the input image is square and that the maximum spatial frequency corresponds to xs/2 points horizontally and and ys/2 points vertically. The following line of code creates an ideal circularly symmetric high pass filter mask:

im_create_fmask(im, 128, 128, 0, .5);

with all values above half the max spatial frequency (corresponding to 32 pixels) set to 1.0 and the remaining set to 0.0. The dc value (corresponding to the frequency (0,0)) is set to 1.0. When the mask is properly scaled and has its four quadrants rotated it is a black circle within a white square. The radius of the circle is determined by fc which is .5*max_spatial_frequency that is, for the example above .5*64=32. The centre of the circle is set to 1.0 (white), in order to allow the dc component to pass unaltered. A circularly symmetric ideal low pass filter mask is constructed in a similar way.

Butterworth high pass/low pass (argno=3):

Each mask needs three arguments: the order, fc and ac. Order corresponds to the order of the Butterworth filter mask, fc is the frequency cutoff and ac is the amplitude cutoff. The same conventions are valid for both fc and ac as for the ideal high pass and low pass filter mask. The amplitude cutoff is determined by ac and corresponds to the percentage of the maximum amplitude at fc. The maximum amplitude is always normalised to 1.0. If the transfer function of the filter is **H** (r) then H(fc) = ac* **H** (0). The transfer function at frequency (0,0) is also set to 1.0.

The transfer function of the Butterworth high pass is:  
**H** (r)=1.0/(1.0+(1.0/ac-1.0)*pow((fc*fc)/(r*r),order)).  
For a Butterworth low pass:  
**H** (r)=1.0/(1.0+(1.0/ac-1.0)*pow((r*r)/(fc*fc),order)).  
Both masks are given in Gonzalez and Wintz (Digital Image Processing, 2nd edn, 1987). By increasing the order, the filter becomes steeper introducing ringing.

Gaussian high pass/low pass (argno=2):

Each of these masks needs 2 arguments: fc and ac. For both arguments the same conventions as for the Butterworth mask are valid. The transfer function of a Gaussian high pass filter mask is given by the equation:  
**H** (r) = 1.0 - exp(log(ac)*r*r/(fc*fc)).  
The corresponding mask for a Gaussian high pass is:  
**H** (f) = exp(log(ac)*r*r/(fc*fc)).  
ac being the amplitude cutoff.

RING PASS - RING REJECT FILTER MASKS (flag: 6 to 11)

A circularly symmetric ring pass filter mask allows all frequencies within a ring, to pass while blocking all other frequencies. The ring is specified by its width and it radius which corresponds to fc the frequency cutoff. The fc is centred within the width and, therefore, the ring starts at point fc-width/2 up to fc+width/2 along the positive horizontal x axis. The reverse happens with a low pass filter mask. The transition is controlled by the frequency cutoff (fc). All masks are circularly symmetric and they are creating by duplicating one forth of them.

Ideal ring pass/ring reject filter masks (argno=2):

An ideal ring pass filter mask has two arguments, the width and the frequency cutoff. The created mask when properly rotated, is a white ring of internal radius fc-df and external radius fc+df, on a black square. All band pass values within the ring are set to 1.0 while the remaining band reject frequencies are set to 0.0. The (0,0) frequency component is set to 1.0. Both fc and width must be either between 0.0 and 1.0, or between 1.0 and xs/2. If both are between 0.0 and 1.0 then the program normalises then to the maximum spatial frequency which is xs/2=ys/2.

An ideal ring reject filter mask is the reverse of the ideal ring pass filter mask, that is it allows all frequencies to get through apart from the frequencies within a ring specified by the args of the function, in a similar way as the ideal ring pass filter.

Butterworth ring pass/ring reject filter masks (argno=4):

Each of these masks has 4 arguments: the order of the filter (order), the frequency cutoff (fc), the width (width) and the amplitude cutoff (ac).  
A Butterworth ring pass filter mask is a circularly symmetric ring shape mask. The profile of the mask along the horizontal positive axis is a shifted low pass Butterworth filter mask, with the maximum value set to 1.0. This mask is similar to the ideal ring pass but the transition between band pass and band reject zones instead of a sharp brick wall, is a shifted Butterworth low pass filter mask. The transfer function of the mask is given by the equation:  
**H** (r)=1./(1.+cnst*pow(((r-fc)*(r-fc)/(w2)),order))  
where cnst=1/ac, w2 = width*width/4.  
Both fc and width should be either between 0.0 and 1.0 or between 1.0 and xs/2 as in the case of the ideal ring pass or ring reject mask. The amplitude cutoff should be always between 0.0 and 1.0. It should be noted that:  
H(fc+df)=H(fc-df)=ac*H(fc)  
The value of **H** (0) at frequency (0,0) has been set to 1.0 in order to allow the dc component of the image to pass unaltered.

For the case of the Butterworth ring reject filter mask, its transfer function is given by the equation:  
**H** (r)=1./(1.+cnst*pow((w2/((r-fc)*(r-fc))),order))  
where cnst=1/ac, w2 = width*width/4.

Gaussian ring pass/ring reject filter masks (argno=3):

Each of these masks takes three arguments: the frequency cutoff (fc), the width (width) and the amplitude cutoff (ac). The conventions for the arguments are the same as for the Butterworth ring pass and ring reject masks above; however the order is not needed.

The transfer function of a Gaussian ring pass filter mask is:  
**H** (r)=exp(log(ac)*(r-fc) * (r-fc)/w2)  
where w2 = width*width/4.

BAND PASS - BAND REJECT MASKS (flag:13 to 17)

These filter masks are used in order to eliminate spatial frequencies around a given frequency. Since the masks must be symmetrical with respect to the origin, they cannot be realised by creating one forth and replicating it four times.

Ideal band pass/band reject filter masks (argno=3):

An ideal band reject filter mask takes three arguments: the coordinates of the centre of the one circle (fcx,fcy) and its radius r. The produced filter mask has all values 0.0 except two disks centred at (fcx,fcy), (-fcx,-fcy) each one having radius r. The two disks have values of 1.0. The value of the mask corresponding to (0,0) spatial frequency, as also set to 1.0.

All three arguments fcx, fcy and r should be either between 0 and 1 or between 1 and the max spatial frequency which is xs/2=ys/2. In the case that the arguments are between 0.0 and 1.0 they are interpreted as percentage of the maximum spatial frequency. For the case of band pass filter masks the value of the (0,0) frequency is set to 1.0 so that the dc component can pass unaltered.

Butterworth band pass/band reject filter masks (argno=4):

A Butterworth band pass/band reject filter mask allows/rejects spatial frequencies around a given frequency. The mask consists of the sum of two Butterworth shape filters centered at (fcx,fcy) and (-fcx,-fcy). The shape of each mask is determined by the parameters of the function. The arguments fcx, fcy and r obey the same conventions as for those of the ideal band pass / band reject masks. The transfer function of the filter at point (0,0) is set to 1.0.

The function works by adding the two Butterworth masks. As a result, if the whole mask is normalised with respect to frequency (fcx,fcy), the cutoff frequency at (fcx+||r||,fcy+||r||) will be different to that of (fcx-||r||,fcy-||r||), since the tail of the mask centered at (-fcx,-fcy) will give a different contribution to (fcx+||r||,fcy+||r||) than that to (fcx-||r||,fcy-||r||). In order to simplify the calculations, the function estimates the amplitude at a cutoff frequency ((fcx-||r||,fcy-||r||) as if the contribution comes only from the mask centred at (fcx,fcy). The side effect of this approach is that for big values of r the cutoff frequency of the filter mask is different at frequencies (fcx+||r||,fcy+||r||) and (fcx+||r||,fcy+||r||).

More specifically, given that each disk has a Butterworth shape of radius r with centres at (x0, y0) and (-x0,-y0), the transfer function of a Butterworth band pass filter mask is given by the equation:  
**H** (d)= { **H1** (d) + **H2** (d) }  
**H1** (d) = cnst1/(1 + cnst2 * pow((d-d0)/r, 2*order))  
**H2** (d) = cnst1/(1 + cnst2 * pow((d+d0)/r, 2*order))  
where  
cnst1=1./(1.+1./(1.+cnst1*pow(d02/((r/2)*(r/2)),order)))  
cnst2=1./ac - 1.,  
d02 = x0*x0+y0*y0.  
With this configuration for d=+d0, H(+d0) = 1.0; for d=-d0 H(-d0) = 1.0. If da=(xa,ya), then for d=+da, H1(+da)=ac and for d=-da, H1(-da)=ac. In the latter case it is assumed that xa=x0*(1-radius/sqrt(x0*x0+y0*y0)) and that ya=y0*(1-radius/sqrt(x0*x0+y0*y0)).

The transfer function of a Butterworth band reject filter **H_bbr** (d) is given by the equation:  
**H_bbr** (d) = 1.0 - **H_bbp** (d),  
where **H_bbp** (d) is the transfer function of the Butterworth bandpass filter defined above.

Gaussian band pass/band reject filter masks (argno=3):

For a Gaussian band pass or band reject filter mask, similar conventions to those of the Butterworth filter masks, are valid however the order as an argument is not needed.

The transfer function of a Gaussian band pass filter mask is given by the equation  
**H** (d)= { **H1** (d) + **H2** (d) }  
**H1** (d) = cnst1 * exp(-cnst2 * (d-d0)*(d-d0)/(r*r))  
**H1** (d) = cnst1 * exp(-cnst2 * (d+d0)*(d+d0)/(r*r))  
where  
cnst1=1/( 1+exp(-cnst*d02/((r/2)*(r/2))) ),  
d02 = x0*x0+y0*y0 and cnst2=-log(ac).

The transfer function of a Gaussian band reject filter **H_gbr** (d) is given by the equation:  
**H_gbr** (d) = 1.0 - **H_gbp** (d),  
where **H_gbp** (d) is the transfer function of the Gaussian bandpass filter defined above.

FRACTAL FILTER MASK (flag:18)

The fractal filter mask should be used only to filter square images of white Gaussian noise in order to create fractal surfaces of a given fractal dimension. The fractal dimension should be between 2.0 and 3.0. The produced mask has a power spectrum which decays according to the rule entered by the parameter fractal dimension.

## Return Value

The function returns 0 on success and -1 on error.

## See Also

***im_flt_image_freq** (3)* .

## Copyright

N. Dessipris

## Author

N. Dessipris - 10/08/1991

## Referenced By

**[im_freqflt](https://linux.die.net/man/3/im_freqflt)** (3)