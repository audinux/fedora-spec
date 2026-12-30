# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Skrewell-FM1.webp

Name: fm1-Skrewell-FM1
Version: 1.8.5
Release: 1%{?dist}
Summary: Inspired by Reaktor's chaotic Skrewell, turned into a 4-track polymetric groovebox for the FM-1. Sculpt living feedback drones and geometric XY visuals, then drive them with 12 algorithmic drum kits, acid bass, poly chords, Elektron-style P-locks, motion recording, and 16 combinable live FX.
License: GPL-3.0
URL: https://github.com/GomSamurai/skrewell-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/skrewellfm1-1.8.5.fwsc

%description
Inspired by Reaktor's chaotic Skrewell, turned into a 4-track polymetric groovebox for the FM-1. Sculpt living feedback drones and geometric XY visuals, then drive them with 12 algorithmic drum kits, acid bass, poly chords, Elektron-style P-locks, motion recording, and 16 combinable live FX.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.8.5-1
- update to Wed Dec 30 2026-1