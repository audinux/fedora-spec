# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-ALTR.webp

Name: fm1-ALTR
Version: 0.1
Release: 1%{?dist}
Summary: An ambient pad for worship. Play a root and hold a chord, or play freely and hold notes. Hall, plate and cloud reverbs, three delays, tone, high and low pass filters and slow movement, with rolling clouds on the screen.
License: GPL-3.0
URL: https://github.com/tdurham442/altr
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/altr-0.1.fwsc

%description
An ambient pad for worship. Play a root and hold a chord, or play freely and hold notes. Hall, plate and cloud reverbs, three delays, tone, high and low pass filters and slow movement, with rolling clouds on the screen.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1-1
- update to Wed Dec 30 2026-1