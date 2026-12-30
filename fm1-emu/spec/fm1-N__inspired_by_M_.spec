# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-N__inspired_by_M_.webp

Name: fm1-N__inspired_by_M_
Version: 1.0
Release: 1%{?dist}
Summary: Generative sequences you shape live, inspired by M from Cycling '74 (originally by Intelligent Music), which I loved on a Macintosh Plus. Four parts keep changing through density, order, transposition, odd tuplets and drifting cycles. Synths and drums inside. Not affiliated with M or its makers.
License: GPL-3.0
URL: https://github.com/shipbuilding/n-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/ninspiredbym-1.0.fwsc

%description
Generative sequences you shape live, inspired by M from Cycling '74 (originally by Intelligent Music), which I loved on a Macintosh Plus. Four parts keep changing through density, order, transposition, odd tuplets and drifting cycles. Synths and drums inside. Not affiliated with M or its makers.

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