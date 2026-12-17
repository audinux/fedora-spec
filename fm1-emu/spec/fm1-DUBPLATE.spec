# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-DUBPLATE.webp

Name: fm1-DUBPLATE
Version: 0.9.3
Release: 1%{?dist}
Summary: Bass music groovebox firmware: eleven styles and 110 pieces, from heavy halftime and grime to footwork, floating jungle, dub roots and a dawn house tilt. An auto-DJ plays a set with drops, breakdowns and builds, and mixes one piece into the next. Record into any part, or turn the composer off and…
License: GPL-3.0
URL: https://github.com/KyleWerle/DUBPLATE
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/dubplate-0.9.3.fwsc

%description
Bass music groovebox firmware: eleven styles and 110 pieces, from heavy halftime and grime to footwork, floating jungle, dub roots and a dawn house tilt. An auto-DJ plays a set with drops, breakdowns and builds, and mixes one piece into the next. Record into any part, or turn the composer off and…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 0.9.3-1
- update to Thu Dec 17 2026-1