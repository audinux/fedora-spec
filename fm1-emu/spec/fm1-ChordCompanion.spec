# Status: active
# Tag: Firmware, Chords
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-ChordCompanion.webp

Name: fm1-ChordCompanion
Version: 0.5.3
Release: 1%{?dist}
Summary: A chord companion: write a progression and a drone, a synth (arpeggio or its own pattern), a bass, a MIDI melody and a drum machine all follow it. Scenes, help cards on every page, ANCHOR and SWELL for playing live.
License: MPL-2.0
URL: https://github.com/Radio32/ChordCompanion
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/chordcompanion-0.5.3.fwsc

%description
A chord companion: write a progression and a drone, a synth (arpeggio or its own pattern), a bass, a MIDI melody and a drum machine all follow it. Scenes, help cards on every page, ANCHOR and SWELL for playing live.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.5.3-1
- update to Wed Dec 30 2026-1