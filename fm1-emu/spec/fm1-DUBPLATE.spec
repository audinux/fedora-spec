# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-DUBPLATE.webp

Name: fm1-DUBPLATE
Version: 0.9.4
Release: 1%{?dist}
Summary: Bass music groovebox firmware: twelve styles and 120 pieces, from heavy halftime and grime to footwork, floating jungle, dub roots, a dawn house tilt and microtonal test tones. An auto-DJ plays a set with drops, breakdowns and builds, and mixes one piece into the next. Record into any part, or…
License: GPL-3.0
URL: https://github.com/KyleWerle/DUBPLATE
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/dubplate-0.9.4.fwsc

%description
Bass music groovebox firmware: twelve styles and 120 pieces, from heavy halftime and grime to footwork, floating jungle, dub roots, a dawn house tilt and microtonal test tones. An auto-DJ plays a set with drops, breakdowns and builds, and mixes one piece into the next. Record into any part, or…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.9.4-1
- update to Wed Dec 30 2026-1