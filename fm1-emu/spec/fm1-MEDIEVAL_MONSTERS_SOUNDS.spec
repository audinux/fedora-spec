# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-MEDIEVAL_MONSTERS_SOUNDS.webp

Name: fm1-MEDIEVAL_MONSTERS_SOUNDS
Version: 1.0.0
Release: 1%{?dist}
Summary: A medieval bestiary groovebox: the monsters in an illuminated book's margins play a shawm, a hurdy-gurdy, a psaltery, bells, a tabor and a Latin chant. Six tracks, per-step sound locks, conditions, MIDI FX, an abbey of eight effects, Bluetooth MIDI and USB audio.
License: MPL-2.0
URL: https://github.com/saulofilho/medieval-monsters-sounds
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/medievalmonsterssounds-1.0.0.fwsc

%description
A medieval bestiary groovebox: the monsters in an illuminated book's margins play a shawm, a hurdy-gurdy, a psaltery, bells, a tabor and a Latin chant. Six tracks, per-step sound locks, conditions, MIDI FX, an abbey of eight effects, Bluetooth MIDI and USB audio.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.0-1
- update to Thu Dec 17 2026-1