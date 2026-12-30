# Status: active
# Tag: Firmware, Chords
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Xchord.webp

Name: fm1-Xchord
Version: 0.4.4
Release: 1%{?dist}
Summary: A chord and scale MIDI controller: every key plays a chord or a note from the scale over USB and Bluetooth MIDI, with a 16-step chord sequencer, strum, CC knobs and a small built-in sound to hear it without a synth.
License: GPL-3.0
URL: https://github.com/xrcstrecords/fm1-xchord
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/xchord-0.4.4.fwsc

%description
A chord and scale MIDI controller: every key plays a chord or a note from the scale over USB and Bluetooth MIDI, with a 16-step chord sequencer, strum, CC knobs and a small built-in sound to hear it without a synth.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.4.4-1
- update to Wed Dec 30 2026-1