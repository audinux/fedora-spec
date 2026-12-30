# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Sillon.webp

Name: fm1-Sillon
Version: 2.1.0
Release: 1%{?dist}
Summary: Sillon turns the FM-1 into a generative ambient, lo-fi and cinematic instrument: 72 Worlds, 24 voices, 13 drum kits, dual drones, a 5-stem mixer, Euclidean grooves, a long-form Director, Evolve and dual-core FX.
License: GPL-3.0
URL: https://github.com/gtredlink/sillon
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/sillon-2.1.0.fwsc

%description
Sillon turns the FM-1 into a generative ambient, lo-fi and cinematic instrument: 72 Worlds, 24 voices, 13 drum kits, dual drones, a 5-stem mixer, Euclidean grooves, a long-form Director, Evolve and dual-core FX.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 2.1.0-1
- update to Wed Dec 30 2026-1