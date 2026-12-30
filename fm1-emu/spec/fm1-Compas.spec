# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Compas.webp

Name: fm1-Compas
Version: 1.5
Release: 1%{?dist}
Summary: Compás 1.5 is a bilingual Latin rhythm section with 38 groove studies, cued song parts, 6/8 and 12/8 step editing, 727 recordings, nine synthesized percussion voices, bass and Kumbia. Undo your last save. Installing firmware erases saved shows.
License: GPL-3.0
URL: https://github.com/TexasRADIO/compas-firmware
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/compas-1.5.fwsc

%description
Compás 1.5 is a bilingual Latin rhythm section with 38 groove studies, cued song parts, 6/8 and 12/8 step editing, 727 recordings, nine synthesized percussion voices, bass and Kumbia. Undo your last save. Installing firmware erases saved shows.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.5-1
- update to Wed Dec 30 2026-1