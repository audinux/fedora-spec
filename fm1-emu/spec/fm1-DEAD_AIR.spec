# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-DEAD_AIR.webp

Name: fm1-DEAD_AIR
Version: 0.4.1
Release: 1%{?dist}
Summary: A haunted radio sampler. Tune twelve stations of static, voices and bells, catch the last second you heard and loop it on two varispeed tape reels with a drum grid and sub bass. A figure in the graveyard comes into focus as the signal locks.
License: MPL-2.0
URL: https://github.com/toonvank/fm1-dead-air
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/deadair-0.4.1.fwsc

%description
A haunted radio sampler. Tune twelve stations of static, voices and bells, catch the last second you heard and loop it on two varispeed tape reels with a drum grid and sub bass. A figure in the graveyard comes into focus as the signal locks.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.4.1-1
- update to Wed Dec 30 2026-1