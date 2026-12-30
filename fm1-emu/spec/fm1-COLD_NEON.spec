# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-COLD_NEON.webp

Name: fm1-COLD_NEON
Version: 1.0.3
Release: 1%{?dist}
Summary: Self-playing ambient night music, generated live, with an animated city on the screen. Press any key and the chords change to fit. Eight songs, twelve effects to combine, keys that feel pressure, MIDI and sound over USB, a sleep timer.
License: GPL-3.0
URL: https://github.com/StandbyLight/cold-neon
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/coldneon-1.0.3.fwsc

%description
Self-playing ambient night music, generated live, with an animated city on the screen. Press any key and the chords change to fit. Eight songs, twelve effects to combine, keys that feel pressure, MIDI and sound over USB, a sleep timer.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.3-1
- update to Wed Dec 30 2026-1