# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-FM1_Foundation.webp

Name: fm1-FM1_Foundation
Version: 1.1.0
Release: 1%{?dist}
Summary: Build polished FM-1 instruments faster with Foundation's responsive accelerating encoders, reusable page families, consistent navigation and LED behavior, and developer diagnostics—built on Charles Vestal's open-source fm1-base.
License: MPL-2.0
URL: https://github.com/BridgeTech-Agent-Lab/foundation
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/foundation-1.1.0.fwsc

%description
Build polished FM-1 instruments faster with Foundation's responsive accelerating encoders, reusable page families, consistent navigation and LED behavior, and developer diagnostics—built on Charles Vestal's open-source fm1-base.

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