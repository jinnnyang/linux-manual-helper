---
title: g_current(1) - Linux man page
source: "https://linux.die.net/man/1/g_current"
---

# g_current(1) - Linux man page

## Name

g_current - calculate current autocorrelation function of system

**VERSION 4.5.4-dev-20110404-bc5695c**

## Synopsis

**g_current -s** *topol.tpr* **-n** *index.ndx* **-f** *traj.xtc* **-o** *current.xvg* **-caf** *caf.xvg* **-dsp** *dsp.xvg* **-md** *md.xvg* **-mj** *mj.xvg* **-mc** *mc.xvg* **-[no]h -[no]version -nice** *int* **-b** *time* **-e** *time* **-dt** *time* **-[no]w -xvg** *enum* **-sh** *int* **-[no]nojump -eps** *real* **-bfit** *real* **-efit** *real* **-bvit** *real* **-evit** *real* **-tr** *real* **-temp** *real*

## Description

**g_current** is a tool for calculating the current autocorrelation function, the correlation of the rotational and translational dipole moment of the system, and the resulting static dielectric constant. To obtain a reasonable result, the index group has to be neutral. Furthermore, the routine is capable of extracting the static conductivity from the current autocorrelation function, if velocities are given. Additionally, an Einstein-Helfand fit can be used to obtain the static conductivity.

The flag **-caf** is for the output of the current autocorrelation function and **-mc** writes the correlation of the rotational and translational part of the dipole moment in the corresponding file. However, this option is only available for trajectories containing velocities. Options **-sh** and **-tr** are responsible for the averaging and integration of the autocorrelation functions. Since averaging proceeds by shifting the starting point through the trajectory, the shift can be modified with **-sh** to enable the choice of uncorrelated starting points. Towards the end, statistical inaccuracy grows and integrating the correlation function only yields reliable values until a certain point, depending on the number of frames. The option **-tr** controls the region of the integral taken into account for calculating the static dielectric constant.

Option **-temp** sets the temperature required for the computation of the static dielectric constant.

Option **-eps** controls the dielectric constant of the surrounding medium for simulations using a Reaction Field or dipole corrections of the Ewald summation (eps=0 corresponds to tin-foil boundary conditions).

**-[no]nojump** unfolds the coordinates to allow free diffusion. This is required to get a continuous translational dipole moment, required for the Einstein-Helfand fit. The results from the fit allow the determination of the dielectric constant for system of charged molecules. However, it is also possible to extract the dielectric constant from the fluctuations of the total dipole moment in folded coordinates. But this option has to be used with care, since only very short time spans fulfill the approximation that the density of the molecules is approximately constant and the averages are already converged. To be on the safe side, the dielectric constant should be calculated with the help of the Einstein-Helfand method for the translational part of the dielectric constant.

## Files

**-s** *topol.tpr* **Input** Structure+mass(db): tpr tpb tpa gro g96 pdb

**-n** *index.ndx* **Input, Opt.** Index file

**-f** *traj.xtc* **Input** Trajectory: xtc trr trj gro g96 pdb cpt

**-o** *current.xvg* **Output** xvgr/xmgr file

**-caf** *caf.xvg* **Output, Opt.** xvgr/xmgr file

**-dsp** *dsp.xvg* **Output** xvgr/xmgr file

**-md** *md.xvg* **Output** xvgr/xmgr file

**-mj** *mj.xvg* **Output** xvgr/xmgr file

**-mc** *mc.xvg* **Output, Opt.** xvgr/xmgr file

## Other Options

**-[no]h** *no* Print help info and quit

**-[no]version** *no* Print version info and quit

**-nice** *int* **0** Set the nicelevel

**-b** *time* **0** First *frame (ps)* to read from trajectory

**-e** *time* **0** Last *frame (ps)* to read from trajectory

**-dt** *time* **0** Only use frame when t MOD dt = first *time (ps)*

**-[no]w** *no* View output **.xvg** , **.xpm** , **.eps** and **.pdb** files

**-xvg** *enum* **xmgrace** xvg plot formatting: **xmgrace** , **xmgr** or **none**

**-sh** *int* **1000** Shift of the frames for averaging the correlation functions and the mean-square displacement.

**-[no]nojump** *yes* Removes jumps of atoms across the box.

**-eps** *real* **0** Dielectric constant of the surrounding medium. eps=0.0 corresponds to eps=infinity (tin-foil boundary conditions).

**-bfit** *real* **100** Begin of the fit of the straight line to the MSD of the translational fraction of the dipole moment.

**-efit** *real* **400** End of the fit of the straight line to the MSD of the translational fraction of the dipole moment.

**-bvit** *real* **0.5** Begin of the fit of the current autocorrelation function to a*tb.

**-evit** *real* **5** End of the fit of the current autocorrelation function to a*tb.

**-tr** *real* **0.25** Fraction of the trajectory taken into account for the integral.

**-temp** *real* **300** Temperature for calculating epsilon.

## See Also

*****[gromacs](https://linux.die.net/man/7/gromacs)** (7)***

More information about **GROMACS** is available at <[http://www.gromacs.org/](http://www.gromacs.org/)>.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUFY81MijXknnrrTOnagu5B8XAWOekJ9OO-MBlw3bhlm9cIMwzQQRwJq0hAqmo2kTdBCxSuinH0_3qpRqr9rxeOBINGqZWlon0E0Zj6uueZIaiYFWkF7tJfLa19rtqzKRORGwIxWH29JnfSXyra4SmFor4yh4opgnS11BoQLDCMjExdVFhLspv3xB7aj6oXY1OgeE7aNSv1uaPv6CGsbk4Fdk7HvfoL-zWt1PVTSm-OqAI9hGhuCsPIXR2uhf7EfVLYHueZw30I7SeFRqhlfCp-VC4LEdeXSZxyZb8_eqMtwOD1kynBGLt5yi9ty7QQzH86Fc3pJN3xkWXsSgs9Y4-D_teg3qYm7VK7cqN5t8T7jzKAUonirl1uFQ95Eysqbm0i_VCKEYRhzGMtbAjvVHRbbYGilHjH1i_s8pBrxIF8Y5EkpzGszSOUfqNvJAP0VDA1TY1g706r1Aap1rzIptpYre0rFO4kOrIQVcuewfsI_4QN2SyA_jpVL4rrwVAV3U72-rcEV-svYLkHSV874a1PB3UpqZERDEDavqAbV4keok34fhN_jr1FaLHo_97w8VgPU07LO5JMMMXx2fDgOrVREfrk-BhWH8M-tbqYulDMZEVCHtvIyPfpdtfdpEsPaRLlqadGOZExYlAAwEhhUddRFI4c8z6v5Cg4ns5jaJUa9pcUV-qErGmFF1D8z8pqtMGHyeZyVmqhbCbxcF3WGArzVlp70x35mMdIDItX9I2Sv5xx89D5E4WkWOHp4gUgHdWMpB0do1rurEkM12gpLy-Xzs70fN-ZbBQB62J8UXJ1oggWWPhwXmN-h0Po3uwazXPJUHN3tnmUwMe7IPHKbx1xHWDD9qAZYNuMk3XazVYET6LO-eR0NA37pRqS6JlWiqxi6E47Ok3tCvUT7mMNR03VJN_bIkqZTbvQQfmgrVIQrTJC-6vSFrXu3vxsDyMfPSXJN4o_wCua2k5Su420Rqz-f80eMAckXGazNhy9ryu5NmlBsM0AT4bUzOgjIaw0g5pQ6oJIaE7zzC33Zr6wct1J-HGHqNuihjZg8yGiPF8HCK-YYuDjl22iXPFU1PBlr0q2cjpVJ-LYEDKrOYvz8YhfTSecSN1l1fZzzzADSRCh-LF09-70von2WpDaWnl8D1__lJf-uN_OTySsmNbuGd0RvhyLRPufw38DkPKSR7nFsVZyrGyBcqytBTTAzahz4yTZXJKedeif5MsGk4Tjy8fTFWrZYgtCjxyPhBWouG-N23-L4PhVvuLoslNBGDYsReiqaY0tUEDQDT7Sd0NF8N41oR00kkXEnd3YKykzzmtm1iXdJ2jgQyzpSWQ5HA1UIyoPy87luOZBL7x3jK_h_28kOWMekJEeR9n55oPbm1eqFHCzZq-MrH82pZaC-CJug_fNW7ATcW9eJbl0DzpP80xQQE4q6X-jRJXrt2D4OY92Fml0pqUiZXZ0JGcYKDY7umiHCBCYsSemdM1DSod3c2BPDX6sSorrj-KjPyntpCSr4FlS4uXTEl4ONDjUP8NMvWql6C-wJ-QsaEiEQR8CP1rHVWzUcGV_fviNk9xuFg9szhLvETOvKjiaMaz-oPQucjiTvKSqasVYZYBIlf-6x3v1jNwuQIBx__xyCxhSsZX17NfhLGnxZfMnePg8En1tOLcH2FeHXddFBKC96XyC5XCs0O5EcsAnV2l825ik1GqS0WKr8X63Jm9suFP21iRHTFDCew7fTt5MT5z-LPdEM9p8AQagol2ctvbWMEC8LF02XyD0B7H3sZw-nge0nWd41QIGLrt1JzfuQtYyb1Qz-0YZ-o7O6RqAyj6h66TE6BtYcNN3RxCqC-iE0XWUwcj6BbBLHjyfSZ5ddLZbyZdNhE6vGWBh3K580ar6tAF81gwnYGmJlp6Vb8pX2rTvk4lHcxYJtSNUMthwHWmqQwa-JF3vqyua3DTblTth5u3rx1runHFhqETxW7rBuHNx9x6QNnEEhXx1l9ncNOnVxBTdy2yH82cYJKfHNgbZi6powuMISWlxz0_Ya7AhF627sXkoFPgjWqtAPx4YpAtoqOBcOx5HHWFZZ66jN3U0k55D6ki1AIhpNBU5vfCXdi-DntE1nbBIZY8fELghH7vf-qj1CpFdBKDlTMSeGLr1l8veXQ0Ky0JAemJgq01iaOu2uJ_zzxdefA82X0cuNeXC5i1dTH7LLXaDjVJoB_T0x1NJjwRox7E6CxP0FFmYdEsBT-XllfMfRhcMrtf7KKQ7el5wTu-GvClGxBwqZtFNTKBjc5iXFWt3083YQQU2YNdp0W9k99V4bHbjNtHBFbf2OGTeIUXpVoEVNs7ImDPT3qwhpXRiMdo3rBEMcnPSYgp0lDunRb9HajxZrItYlUeJBvm9afjs1e2khW7R0sZjidnsPWftYR4hf3yTLzx7C9X1Y65q3CpeUyAGtGlrvbSLLZFrKzxPxkTZTxuOwvCst53regMTkmKt2giDbt8Di_eOzRt44pj9rS87tzHJ-MAS-lML9ZypwHYQk51N6xeRsPCFA4o9pD-cUuyHXE3KPgbj3jdsjgqdWylzeeaU2W_HnUxyTKj3HlG4CKhbTSHVMcOOa9DAvKJDqx5myPMFbDT6tEs6aeP53Cl1FnPlVaYG81jc889n_ovQRQ6VbDW1Vqr_QE2FB-1C4kc1ynibDOqhQZXNp4vr02Y10m0yzAWLS2cL9vV3ENcVxW9ZTpavQSnI5TkgcUvf7Fa5i5DH6W6DXkcdc2_F5a_91Gv2NY74ABz2oh4dVwlayKxpafRdQEzCru7q_F3eIHwR4-LxQuUGzBFEc662F9EshdWgp2jVML0Qqq9goHvMb2ELSv8FQ73aq25z4KKMNpQNgE9o6n4qUq3FwwBRJSUvt0JYBGCoGGrZvxeJegLnptGpzRLCcSE4abxzK_46hfkOuCy3QD4jCzVoquKhr3cBNkLwqyylOLhdijTrzdN81z-zJlglm_siica5&opi=122715837)Learn moreReplayLearn more