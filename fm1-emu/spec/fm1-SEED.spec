# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-SEED.webp

Name: fm1-SEED
Version: 0.071
Release: 1%{?dist}
Summary: A number is a song. Dial any number up to 999 999 999, press REC, and SEED composes a whole dance track of four to seven minutes: 64 kinds in 8 genres. Play on top, swap its instruments, loop its parts, punch in effects, keep favorites. The same number is always the same song.
License: MIT
URL: https://github.com/ascorbin/seed
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/seed-0.071.fwsc

%description
A number is a song. Dial any number up to 999 999 999, press REC, and SEED composes a whole dance track of four to seven minutes: 64 kinds in 8 genres. Play on top, swap its instruments, loop its parts, punch in effects, keep favorites. The same number is always the same song.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.071-1
- update to Wed Dec 30 2026-1