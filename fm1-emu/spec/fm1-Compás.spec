# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer

Name: fm1-Compás
Version: 1.4
Release: 1%{?dist}
Summary: Compás 1.4 is a bilingual Latin rhythm section with 38 sourced groove studies, 6/8 and 12/8, cued song parts, 727 percussion, bass and effects. Shape hit timing, Tighten and flams; stronger output and saved shows.
License: GPL-3.0
URL: https://github.com/TexasRADIO/compas-firmware
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/compas-1.4-rc6.fwsc

%description
Compás 1.4 is a bilingual Latin rhythm section with 38 sourced groove studies, 6/8 and 12/8, cued song parts, 727 percussion, bass and effects. Shape hit timing, Tighten and flams; stronger output and saved shows.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Mon Dec 14 2026 Yann Collette <ycollette.nospam@free.fr> - 1.4-1
- update to Mon Dec 14 2026-1