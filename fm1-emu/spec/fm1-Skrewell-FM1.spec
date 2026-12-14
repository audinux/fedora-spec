# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer

Name: fm1-Skrewell-FM1
Version: 1.8.5
Release: 1%{?dist}
Summary: 4-track 64-step polymetric groovebox: 3-voice Skrewell + SHP visual engine (32 presets), 12 drum kits with microtiming, 16+16 Bass & Poly Lead presets, hold-key P-locks & trig conditions, song mode, macro motion rec, 16 combinable live FX, 8 A/B flash projects, and 240x240 visualisers.
License: GPL-3.0
URL: https://github.com/GomSamurai/skrewell-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/skrewellfm1-1.8.5.fwsc

%description
4-track 64-step polymetric groovebox: 3-voice Skrewell + SHP visual engine (32 presets), 12 drum kits with microtiming, 16+16 Bass & Poly Lead presets, hold-key P-locks & trig conditions, song mode, macro motion rec, 16 combinable live FX, 8 A/B flash projects, and 240x240 visualisers.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Mon Dec 14 2026 Yann Collette <ycollette.nospam@free.fr> - 1.8.5-1
- update to Mon Dec 14 2026-1