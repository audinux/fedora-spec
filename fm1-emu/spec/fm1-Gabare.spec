# Status: active
# Tag: Firmware, Tracker
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Gabare.webp

Name: fm1-Gabare
Version: 0.15
Release: 1%{?dist}
Summary: KAWA's pocket tracker with 21 synth engines from Skiff, JIANT, SLOOP, Clipper and Guru-600 (P600), 578 factory sounds, a 15-mode arpeggiator, chords, scenes, MIDI by channel, the FM-1's own voices and DX7 banks on the FM track, songs to and from Fm1Studio. A fork of KAWA.
License: GPL-3.0
URL: https://github.com/jpa67/Gabare
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/gabare-0.15.fwsc

%description
KAWA's pocket tracker with 21 synth engines from Skiff, JIANT, SLOOP, Clipper and Guru-600 (P600), 578 factory sounds, a 15-mode arpeggiator, chords, scenes, MIDI by channel, the FM-1's own voices and DX7 banks on the FM track, songs to and from Fm1Studio. A fork of KAWA.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.15-1
- update to Wed Dec 30 2026-1