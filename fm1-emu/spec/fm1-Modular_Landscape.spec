# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Modular_Landscape.webp

Name: fm1-Modular_Landscape
Version: 0.4.2
Release: 1%{?dist}
Summary: Modular Landscape turns the FM-1 into a bowed folk guitar, recorded by the composer for this instrument, with effects made for film music: sustain, breath, an octave below, a drone, distance, a mute, an echo. One sound, no menus. The screen shows the stereo image of what you play.
License: GPL-3.0
URL: https://github.com/bunglesociety/modular-landscape
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/modularlandscape-1-v0.4.2.fwsc

%description
Modular Landscape turns the FM-1 into a bowed folk guitar, recorded by the composer for this instrument, with effects made for film music: sustain, breath, an octave below, a drone, distance, a mute, an echo. One sound, no menus. The screen shows the stereo image of what you play.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.4.2-1
- update to Wed Dec 30 2026-1