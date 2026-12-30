# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Sillage.webp

Name: fm1-Sillage
Version: 3.9.1
Release: 1%{?dist}
Summary: Sillage 3.9.1: an 8-track groovebox for the M-VAVE FM-1, based on Skiff and Felucca. Up to 256 steps per track with flexible A-B-C-D lengths, polymeter and 454 presets. Five-table wavetable engine with morphing, tempo sync and drift. Latched GLO opens LIVE JAM: mute/solo tracks, select a track…
License: GPL-3.0
URL: https://github.com/lelacnoir-lab/Sillage
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/sillage-3.9.1.fwsc

%description
Sillage 3.9.1: an 8-track groovebox for the M-VAVE FM-1, based on Skiff and Felucca. Up to 256 steps per track with flexible A-B-C-D lengths, polymeter and 454 presets. Five-table wavetable engine with morphing, tempo sync and drift. Latched GLO opens LIVE JAM: mute/solo tracks, select a track…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 3.9.1-1
- update to Wed Dec 30 2026-1