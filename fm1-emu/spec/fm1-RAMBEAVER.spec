# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-RAMBEAVER.webp

Name: fm1-RAMBEAVER
Version: 745
Release: 1.hub%{?dist}
Summary: A side-scrolling action game with synthesized music, sound effects and character voices. Defend the dam, ride through robot city, fly to the data center and stop Mother.
License: GPL-3.0
URL: https://github.com/adamcharleswilsonmusic-code/RAMBEAVER
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/rambeaver-745-hub.fwsc

%description
A side-scrolling action game with synthesized music, sound effects and character voices. Defend the dam, ride through robot city, fly to the data center and stop Mother.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 745-1.hub
- update to Wed Dec 30 2026-1