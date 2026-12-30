# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Niagara_Drift.webp

Name: fm1-Niagara_Drift
Version: 0.5
Release: 1%{?dist}
Summary: Two drones you play by shaping them, from a glowing hum to harsh, self-oscillating sound: virtual-analog waves or six Mutable Instruments Plaits engines, with Rings strings ringing in sympathy. Presets for instant textures, macros to play over them, and an LFO, Swell and Drift that keep them moving.
License: GPL-3.0
URL: https://github.com/evanyerburgh/niagara-drift
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/niagara-0.5.fwsc

%description
Two drones you play by shaping them, from a glowing hum to harsh, self-oscillating sound: virtual-analog waves or six Mutable Instruments Plaits engines, with Rings strings ringing in sympathy. Presets for instant textures, macros to play over them, and an LFO, Swell and Drift that keep them moving.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.5-1
- update to Wed Dec 30 2026-1