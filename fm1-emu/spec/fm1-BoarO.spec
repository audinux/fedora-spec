# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-BoarO.webp

Name: fm1-BoarO
Version: 1.1.0
Release: 1%{?dist}
Summary: A Toro/Taurus-inspired low-register monophonic synthesizer.👣
License: MPL-2.0
URL: https://github.com/BridgeTech-Agent-Lab/boaro
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/boaro-1.1.0.fwsc

%description
A Toro/Taurus-inspired low-register monophonic synthesizer.👣

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1.0-1
- update to Wed Dec 30 2026-1