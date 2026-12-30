# Status: active
# Tag: Firmware, Chords
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Chord_Jam_FM-1.webp

Name: fm1-Chord_Jam_FM-1
Version: 0.1.1
Release: 1%{?dist}
Summary: A fun test of Chord Jam on the FM-1. Pick one of 12 genres and a small band plays chord progressions as a song, with drums, bass and a little tune. Play chords that stay in the key and a melody that cannot leave the scale, roll new progressions, or let it run by itself. Beta.
License: GPL-3.0
URL: https://github.com/winniegotmilk/ChordJam-FM1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/chordjamfm1-0.1.1.fwsc

%description
A fun test of Chord Jam on the FM-1. Pick one of 12 genres and a small band plays chord progressions as a song, with drums, bass and a little tune. Play chords that stay in the key and a melody that cannot leave the scale, roll new progressions, or let it run by itself. Beta.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.1-1
- update to Wed Dec 30 2026-1