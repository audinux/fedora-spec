# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-MDMA.webp

Name: fm1-MDMA
Version: 0.5.7
Release: 1%{?dist}
Summary: Independent performance firmware for the M-VAVE FM-1.
License: GPL-3.0
URL: https://github.com/mdmarinato/MDMA/discussions
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/mdma-0.5.7.fwsc

%description
Independent performance firmware for the M-VAVE FM-1.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 0.5.7-1
- update to Thu Dec 17 2026-1