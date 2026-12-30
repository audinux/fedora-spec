# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-STAMPF.webp

Name: fm1-STAMPF
Version: 2.3.2
Release: 1%{?dist}
Summary: A groovebox for tekno and tribe. 10 tracks, 16 steps, up to 8 bars, 32 synthesized engines: kicks from 808 to distorted 909, acid, reese, hoover, deep drones. Hold the PERF key for retrigger, distortion, filter sweeps or dub echo. Built on fm1-dock by Joakim Eriksson.
License: GPL-3.0
URL: https://github.com/2benten3/stampf
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/stampf-2.3.2.fwsc

%description
A groovebox for tekno and tribe. 10 tracks, 16 steps, up to 8 bars, 32 synthesized engines: kicks from 808 to distorted 909, acid, reese, hoover, deep drones. Hold the PERF key for retrigger, distortion, filter sweeps or dub echo. Built on fm1-dock by Joakim Eriksson.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 2.3.2-1
- update to Wed Dec 30 2026-1