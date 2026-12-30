# Status: active
# Tag: Firmware, Chords
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-pbot.webp

Name: fm1-pbot
Version: 1.0
Release: 1%{?dist}
Summary: A chord and song sketchpad: play chords by degree, chain them into sections and parts, and let it write the bridge between keys. Adds drums by style, bass lines that follow the chords and a melody loop, to catch an idea fast. Built on Skiff and Felucca.
License: GPL-3.0
URL: https://github.com/carloabh/pibot-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/bot-1.0.fwsc

%description
A chord and song sketchpad: play chords by degree, chain them into sections and parts, and let it write the bridge between keys. Adds drums by style, bass lines that follow the chords and a melody loop, to catch an idea fast. Built on Skiff and Felucca.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0-1
- update to Wed Dec 30 2026-1