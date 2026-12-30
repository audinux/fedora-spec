# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Caravel.webp

Name: fm1-Caravel
Version: 2.5.0
Release: 1%{?dist}
Summary: Caravel is a living ambient drone machine for the FM-1: drifting generators, string and choir pads, sound frozen into STASIS clouds. Knobs hang on springs, one chord progression steers four tracks, REC keeps the loop you just played. Syncs to MIDI clock over USB or TRS; per-track channels, CC learn.
License: GPL-3.0
URL: https://github.com/bonszaimusic/caravel
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/caravel-2.5.0.fwsc

%description
Caravel is a living ambient drone machine for the FM-1: drifting generators, string and choir pads, sound frozen into STASIS clouds. Knobs hang on springs, one chord progression steers four tracks, REC keeps the loop you just played. Syncs to MIDI clock over USB or TRS; per-track channels, CC learn.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 2.5.0-1
- update to Wed Dec 30 2026-1