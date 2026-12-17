# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-SIDOU.webp

Name: fm1-SIDOU
Version: 2.1.1
Release: 1%{?dist}
Summary: Turns the FM-1 into a C64 SID machine: two SIDs measured on real chips, a GoatTracker 2 tracker-sequencer with swing, Euclid, ratchets and punch pads, .sid playback, .sid to song and sounds, LAB, DAW parts and chords, AI-made songs and sounds, Bluetooth MIDI, Bluetooth and USB keyboards, Live Link.
License: GPL-3.0
URL: https://github.com/dsablic/sidou
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/sidou-2.1.1.fwsc

%description
Turns the FM-1 into a C64 SID machine: two SIDs measured on real chips, a GoatTracker 2 tracker-sequencer with swing, Euclid, ratchets and punch pads, .sid playback, .sid to song and sounds, LAB, DAW parts and chords, AI-made songs and sounds, Bluetooth MIDI, Bluetooth and USB keyboards, Live Link.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 2.1.1-1
- update to Thu Dec 17 2026-1