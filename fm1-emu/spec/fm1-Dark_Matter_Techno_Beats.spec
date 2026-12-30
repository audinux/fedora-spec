# Status: active
# Tag: Firmware, Drum
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Dark_Matter_Techno_Beats.webp

Name: fm1-Dark_Matter_Techno_Beats
Version: 0.3.1
Release: 1%{?dist}
Summary: Rumbling live techno beats for the M-VAVE FM-1: 16 presets from intro to peak and outro, a kick that never stops, off-beat rumble, hats, metal and clap at 135 BPM in F minor. One half of the Dark Matter two-FM-1 liveset; follows MIDI clock.
License: MPL-2.0
URL: https://github.com/spmstoutjesdijk-star/dark-matter-techno-beats
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/darkmattertechnobeats-0.3.1.fwsc

%description
Rumbling live techno beats for the M-VAVE FM-1: 16 presets from intro to peak and outro, a kick that never stops, off-beat rumble, hats, metal and clap at 135 BPM in F minor. One half of the Dark Matter two-FM-1 liveset; follows MIDI clock.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.3.1-1
- update to Wed Dec 30 2026-1