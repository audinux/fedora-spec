# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-Tessera_MIDI.webp

Name: fm1-Tessera_MIDI
Version: 1.1
Release: 1%{?dist}
Summary: The FM-1 as the sequencer at the centre of your setup. Tessera's generators, harmony and long-form shaping drive your synths, drum machines and modular over MIDI: 8 tracks, 32 mods, chords on any track, MIDI effects, routing, scenes and drum lanes. It makes no sound of its own.
License: GPL-3.0
URL: https://github.com/Rastapopolix/tessera
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/tessera-midi-1.1+6483aae1.fwsc

%description
The FM-1 as the sequencer at the centre of your setup. Tessera's generators, harmony and long-form shaping drive your synths, drum machines and modular over MIDI: 8 tracks, 32 mods, chords on any track, MIDI effects, routing, scenes and drum lanes. It makes no sound of its own.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1-1
- update to Thu Dec 17 2026-1