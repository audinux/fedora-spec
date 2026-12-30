# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-FM-1_Midi-Mania.webp

Name: fm1-FM-1_Midi-Mania
Version: 0.9.4
Release: 1%{?dist}
Summary: A rhythm game for the FM-1. Load songs from the browser Studio, turn any MIDI file into a song: your part's notes fall to the keys and you play KEYS, DRUMS, GUITAR or BASS while the FM-1 plays the rest on its synth engines. Every note judged, with combos and best scores.
License: GPL-3.0
URL: https://github.com/shan-sherif/fm-1-midi-mania
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fm1midimania-0.9.4.fwsc

%description
A rhythm game for the FM-1. Load songs from the browser Studio, turn any MIDI file into a song: your part's notes fall to the keys and you play KEYS, DRUMS, GUITAR or BASS while the FM-1 plays the rest on its synth engines. Every note judged, with combos and best scores.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.9.4-1
- update to Wed Dec 30 2026-1