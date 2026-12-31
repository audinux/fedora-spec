# Status: active
# Tag: Firmware, Drum
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Dark_Matter_Techno_Beats.webp

Name: fm1-Dark_Matter_Techno_Beats
Version: 1.0
Release: 1%{?dist}
Summary: Dark rumbling live techno beats for the M-VAVE FM-1: 16 presets from intro to peak and outro, a kick that never stops, off-beat rumble, dry hats, metal and clap at 135 BPM in F minor. The carrying half, made to pair with Dark Matter Techno Patterns; MIDI clock.
License: MPL-2.0
URL: https://github.com/spmstoutjesdijk-star/dark-matter-techno-beats
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/darkmattertechnobeats-1.0.fwsc

%description
Dark rumbling live techno beats for the M-VAVE FM-1: 16 presets from intro to peak and outro, a kick that never stops, off-beat rumble, dry hats, metal and clap at 135 BPM in F minor. The carrying half, made to pair with Dark Matter Techno Patterns; MIDI clock.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 31 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0-1
- update to Thu Dec 31 2026-1