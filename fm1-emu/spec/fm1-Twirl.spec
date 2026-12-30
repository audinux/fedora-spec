# Status: active
# Tag: Firmware, Tracker
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Twirl.png

Name: fm1-Twirl
Version: 0.4
Release: 1%{?dist}
Summary: A friendly five-track tracker a child can read. Lanes run left to right, notes are blocks put in with the keys, drums are pictures, patterns chain into a song. Eight lessons, eight songs, 30 sounds, chords, safe scales, swing and a play-along game. One line always says what to press.
License: GPL-3.0
URL: https://github.com/euskali/FM1-TWIRL
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/twirl-0.4.fwsc

%description
A friendly five-track tracker a child can read. Lanes run left to right, notes are blocks put in with the keys, drums are pictures, patterns chain into a song. Eight lessons, eight songs, 30 sounds, chords, safe scales, swing and a play-along game. One line always says what to press.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.4-1
- update to Wed Dec 30 2026-1