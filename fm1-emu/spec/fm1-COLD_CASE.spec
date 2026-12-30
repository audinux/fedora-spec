# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-COLD_CASE.webp

Name: fm1-COLD_CASE
Version: 1.0
Release: 1%{?dist}
Summary: Lo-fi noir groovebox: a noir jazz band (brushes, upright bass, electric piano, muted trumpet) plays a case of six 1-bit animated scenes in the rain. Chord plans write the parts; RAIN floods sound and screen; leave it alone and STAKEOUT plays the night by itself. Six case files to start from, and a…
License: GPL-3.0
URL: https://github.com/saulofilho/cold-case-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/coldcase-1.0.fwsc

%description
Lo-fi noir groovebox: a noir jazz band (brushes, upright bass, electric piano, muted trumpet) plays a case of six 1-bit animated scenes in the rain. Chord plans write the parts; RAIN floods sound and screen; leave it alone and STAKEOUT plays the night by itself. Six case files to start from, and a…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0-1
- update to Wed Dec 30 2026-1