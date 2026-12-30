# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-ArpAttack.webp

Name: fm1-ArpAttack
Version: 1.2.0
Release: 1%{?dist}
Summary: A generative arpeggiator and sequencer that turns held chords into eight independent parts, including arpeggios, bass, pads, melodies, and drums. Play from the FM-1 keys or a MIDI keyboard, then send all eight parts to a DAW or other synths over USB.
License: GPL-3.0
URL: https://github.com/TechRabble/ArpAttack
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/arpattack-1.2.0.fwsc

%description
A generative arpeggiator and sequencer that turns held chords into eight independent parts, including arpeggios, bass, pads, melodies, and drums. Play from the FM-1 keys or a MIDI keyboard, then send all eight parts to a DAW or other synths over USB.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.0-1
- update to Wed Dec 30 2026-1