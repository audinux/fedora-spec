# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Modular_Compagnon_FM-1.webp

Name: fm1-Modular_Compagnon_FM-1
Version: 0.9.3
Release: 1.beta%{?dist}
Summary: Modular Compagnon on the FM-1: sixteen sounds from the Modular Town plugin, an arpeggiator that follows your DAW, a gliding echo, a tape that keeps your sketches, and a little companion living in the screen: a black cat, a fox, a robot or a goldfish. One control, one job.
License: GPL-3.0
URL: https://github.com/bunglesociety/modular-compagnon-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/modularcompagnonfm1-0.9.3-beta.fwsc

%description
Modular Compagnon on the FM-1: sixteen sounds from the Modular Town plugin, an arpeggiator that follows your DAW, a gliding echo, a tape that keeps your sketches, and a little companion living in the screen: a black cat, a fox, a robot or a goldfish. One control, one job.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.9.3-1.beta
- update to Wed Dec 30 2026-1