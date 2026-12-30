# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Terykons.webp

Name: fm1-Terykons
Version: 1.12.0
Release: 1%{?dist}
Summary: Four synth tracks on all 24 Mutable Instruments Plaits engines and four drum tracks. 64 steps with parameter locks, songs, scales and chords, two scenes to morph between live, drive, reverb and echo. Sound to Bluetooth headphones, Ableton Link, USB audio with every track on its own channel.
License: GPL-3.0
URL: https://github.com/gravkode/gravkode-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/terykons-1.12.0.fwsc

%description
Four synth tracks on all 24 Mutable Instruments Plaits engines and four drum tracks. 64 steps with parameter locks, songs, scales and chords, two scenes to morph between live, drive, reverb and echo. Sound to Bluetooth headphones, Ableton Link, USB audio with every track on its own channel.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.12.0-1
- update to Wed Dec 30 2026-1