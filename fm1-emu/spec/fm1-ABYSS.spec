# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer

Name: fm1-ABYSS
Version: 1.3
Release: 1%{?dist}
Summary: An experimental noise synth inspired by the APTBS x Death By Audio Synthesizer: cross-modulating oscillators, six noise types, eight textures (amp feedback, howl, hum, bad cable, radio static, scrape, motor, shred), a no-input LOOP, drives, PT2399-style delays, reverb, master tape. 30 sounds.
License: GPL-3.0
URL: https://github.com/Tentacletunes/abyss
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/abyss-1.3.fwsc

%description
An experimental noise synth inspired by the APTBS x Death By Audio Synthesizer: cross-modulating oscillators, six noise types, eight textures (amp feedback, howl, hum, bad cable, radio static, scrape, motor, shred), a no-input LOOP, drives, PT2399-style delays, reverb, master tape. 30 sounds.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Mon Dec 14 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3-1
- update to Mon Dec 14 2026-1