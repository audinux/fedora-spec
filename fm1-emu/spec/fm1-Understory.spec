# Status: active
# Tag: Firmware, Drum
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Understory.webp

Name: fm1-Understory
Version: 0.9.1
Release: 1%{?dist}
Summary: Foley drum machine for organic house: 11 tracks, 152 sounds (synth kicks, twigs, leaves, paper, water, glass, hand drums and claps layered with foley), 54 presets, 16 effects to play live, one-button background noise and cinematic landscapes that move with the hits.
License: GPL-3.0
URL: https://github.com/nsairus/moss-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/understory-0.9.1.fwsc

%description
Foley drum machine for organic house: 11 tracks, 152 sounds (synth kicks, twigs, leaves, paper, water, glass, hand drums and claps layered with foley), 54 presets, 16 effects to play live, one-button background noise and cinematic landscapes that move with the hits.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.9.1-1
- update to Wed Dec 30 2026-1