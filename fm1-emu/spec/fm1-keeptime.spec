# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-keeptime.webp

Name: fm1-keeptime
Version: 0.8
Release: 1%{?dist}
Summary: A groovebox you play as a tower defence game. Monsters march in tempo, and each tower plays its own sound as they pass, from its own 4 to 32 step sequencer. Eight sound engines, 68 presets, boss solos to play back, a jam mode with no monsters, four themes, 20 songs and MIDI clock.
License: MPL-2.0
URL: https://github.com/bitmat1/keeptime
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/keeptime-0.8.fwsc

%description
A groovebox you play as a tower defence game. Monsters march in tempo, and each tower plays its own sound as they pass, from its own 4 to 32 step sequencer. Eight sound engines, 68 presets, boss solos to play back, a jam mode with no monsters, four themes, 20 songs and MIDI clock.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.8-1
- update to Wed Dec 30 2026-1