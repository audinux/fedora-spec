# Status: active
# Tag: Firmware, Drum
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Burger_Studio_FM-1.webp

Name: fm1-Burger_Studio_FM-1
Version: 1.8.2
Release: 1.bs24%{?dist}
Summary: Sampling-first firmware built on Felucca 1.8.2. A SAMPLE row on HOME opens EDIT SAMPLE to trim and slice the three user slots, and one sample can span two or three slots, up to about 84 seconds. Use it alone or with the Burger Studio app for Android, which sends samples over USB.
License: GPL-3.0
URL: https://github.com/perawoga2-coder/Fm1sampa
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/burgerstudiofm1-1.8.2-bs24.fwsc

%description
Sampling-first firmware built on Felucca 1.8.2. A SAMPLE row on HOME opens EDIT SAMPLE to trim and slice the three user slots, and one sample can span two or three slots, up to about 84 seconds. Use it alone or with the Burger Studio app for Android, which sends samples over USB.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.8.2-1.bs24
- update to Wed Dec 30 2026-1