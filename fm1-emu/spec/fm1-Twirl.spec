# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer

Name: fm1-Twirl
Version: 0.1
Release: 1%{?dist}
Summary: A friendly four-track tracker a child can read. Lanes run left to right, notes are blocks put in with the keys, drums are pictures, patterns chain into a song. Five built-in lessons, eight songs, chords, safe scales and a play-along game. One line always says what to press.
License: GPL-3.0
URL: https://github.com/euskali/FM1-TWIRL
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/twirl-0.1.fwsc

%description
A friendly four-track tracker a child can read. Lanes run left to right, notes are blocks put in with the keys, drums are pictures, patterns chain into a song. Five built-in lessons, eight songs, chords, safe scales and a play-along game. One line always says what to press.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Mon Dec 14 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1-1
- update to Mon Dec 14 2026-1