# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-ND-07____MONOLITH.webp

Name: fm1-ND-07____MONOLITH
Version: 1.0.1
Release: 1%{?dist}
Summary: A pocket sound-design station for game audio. Seven engines: a synth or the sound chips of six consoles (YM2149, YM2612, SPC700, SCSP, DMG, 2A03). 19 pages from source to delivery, HAPPY ACCIDENT, VARIATION, PHYSICS and BATCH. Pairs with ND-07 // MONOLITH for REAPER.
License: GPL-3.0
URL: https://github.com/richcer87/ND07-MONOLITH-FM-1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/nd07monolith-1.0.1.fwsc

%description
A pocket sound-design station for game audio. Seven engines: a synth or the sound chips of six consoles (YM2149, YM2612, SPC700, SCSP, DMG, 2A03). 19 pages from source to delivery, HAPPY ACCIDENT, VARIATION, PHYSICS and BATCH. Pairs with ND-07 // MONOLITH for REAPER.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.1-1
- update to Wed Dec 30 2026-1