# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Penumbra.webp

Name: fm1-Penumbra
Version: 1.14
Release: 1%{?dist}
Summary: An ambient space-drone synth that plays itself until you do. Drone voices drift in and out, a far-off voice sings, and the sound glides from scene to scene as an eclipse crosses the screen. Every key is in tune, and loops follow each key change. A thick, slow drone, like the Solar 42.
License: GPL-3.0
URL: https://github.com/MadMooneyham/Penumbra/discussions
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/penumbra-1.14.fwsc

%description
An ambient space-drone synth that plays itself until you do. Drone voices drift in and out, a far-off voice sings, and the sound glides from scene to scene as an eclipse crosses the screen. Every key is in tune, and loops follow each key change. A thick, slow drone, like the Solar 42.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.14-1
- update to Wed Dec 30 2026-1