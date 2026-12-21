# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer

Name: fm1-Submerged
Version: 1.0.1
Release: 1%{?dist}
Summary: Submerged
License: GPL-3.0
URL: https://github.com/alb-bis/Submerged
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/submerged-1.0.1.fwsc

%description
Submerged

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Mon Dec 21 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.1-1
- update to Mon Dec 21 2026-1