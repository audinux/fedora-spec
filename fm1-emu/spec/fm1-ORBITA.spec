# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# fm1-ORBITA.webp

Name: fm1-ORBITA
Version: 2.0.15
Release: 1%{?dist}
Summary: A generative FM instrument: three voices play interlocking euclidean rhythms while the screen draws their orbits live as Lissajous figures, polar roses and epicycles. NEW: ARP opens SOUNDS, pick each voice from 33 sounds. Turn density, phase and FM ratio, switch scenes, play the keys over it.
License: GPL-3.0
URL: https://github.com/drophlex/ORBITA
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/orbita-2.0.14.fwsc

%description
A generative FM instrument: three voices play interlocking euclidean rhythms while the screen draws their orbits live as Lissajous figures, polar roses and epicycles. NEW: ARP opens SOUNDS, pick each voice from 33 sounds. Turn density, phase and FM ratio, switch scenes, play the keys over it.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 2.0.15-1
- update to Thu Dec 17 2026-1