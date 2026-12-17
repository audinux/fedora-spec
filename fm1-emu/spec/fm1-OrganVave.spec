# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-OrganVave.webp

Name: fm1-OrganVave
Version: 1.1.0
Release: 1%{?dist}
Summary: A Hammond B3 emulation for the FM-1 and SMK-37. Based on our beloved SetBFree with extras added.
License: GPL-3.0
URL: https://github.com/ruppert/organvave
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/organvave-1.1.0.fwsc

%description
A Hammond B3 emulation for the FM-1 and SMK-37. Based on our beloved SetBFree with extras added.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1.0-1
- update to Thu Dec 17 2026-1