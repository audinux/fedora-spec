# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# fm1-MDMA.webp

Name: fm1-MDMA
Version: 1.2.7
Release: 1%{?dist}
Summary: Performance firmware for FM-1 with built-in Wi-Fi, Bluetooth, live radio, sampling, and FM Reader accessibility
License: GPL-3.0
URL: https://github.com/mdmarinato/MDMA/discussions
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/mdma-1.2.7.fwsc

%description
Performance firmware for FM-1 with built-in Wi-Fi, Bluetooth, live radio, sampling, and FM Reader accessibility

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sun Dec 27 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.7-1
- update to Sun Dec 27 2026-1