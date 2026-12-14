# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer

Name: fm1-SPAMPY
Version: 2.0
Release: 1%{?dist}
Summary: SPAMPY 1.1: five-track synthwave FM-1 firmware with 170 synth presets, 44 drum kits including KAVINSKY, scenes, effects, 10 synthwave/atmospheric arpeggiators, extended envelope controls, corrected MIDI channel routing (no unintended synth or drum track triggering), dual-flash compatibility for…
License: GPL-3.0
URL: https://github.com/Spampy-Droid/SPAMPY-0.0-r949
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/spampy-2.0.fwsc

%description
SPAMPY 1.1: five-track synthwave FM-1 firmware with 170 synth presets, 44 drum kits including KAVINSKY, scenes, effects, 10 synthwave/atmospheric arpeggiators, extended envelope controls, corrected MIDI channel routing (no unintended synth or drum track triggering), dual-flash compatibility for…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Mon Dec 14 2026 Yann Collette <ycollette.nospam@free.fr> - 2.0-1
- update to Mon Dec 14 2026-1