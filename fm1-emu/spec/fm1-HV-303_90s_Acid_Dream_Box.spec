# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-HV-303_90s_Acid_Dream_Box.png

Name: fm1-HV-303_90s_Acid_Dream_Box
Version: 2.2.14
Release: 1.3030%{?dist}
Summary: HV-303 90s Acid Dream Box: TB-303-style acid synth for the M-VAVE FM-1. ORIGINAL and DEVILFISH models, ACID GEN with EVOLVE, GHOST generative pad, 303 delay and reverb, 10-band 303 EQ, LIVE and RADIO with a robot DJ, calmer pads, house song structure, and Hanz Volt's own 808 and 909 drum recordings.
License: GPL-3.0
URL: https://github.com/HanzVolt/HV-303
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/hv30390saciddreambox-2.2.14-3030.fwsc

%description
HV-303 90s Acid Dream Box: TB-303-style acid synth for the M-VAVE FM-1. ORIGINAL and DEVILFISH models, ACID GEN with EVOLVE, GHOST generative pad, 303 delay and reverb, 10-band 303 EQ, LIVE and RADIO with a robot DJ, calmer pads, house song structure, and Hanz Volt's own 808 and 909 drum recordings.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 2.2.14-1.3030
- update to Wed Dec 30 2026-1