# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Fernbedienung.webp

Name: fm1-Fernbedienung
Version: 1.2
Release: 1%{?dist}
Summary: Turns the FM-1 into the USB audio interface and the full controller for the iOS app Steckfeld SF1 on iPad and iPhone. The screen shows the same values as Steckfeld, so you can edit every module from the FM-1 without opening the programmer. The hacker crews get their own screens on the FM-1 too.
License: GPL-3.0
URL: https://github.com/DPangerl/fernbedienung
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fernbedienung-1.2.fwsc

%description
Turns the FM-1 into the USB audio interface and the full controller for the iOS app Steckfeld SF1 on iPad and iPhone. The screen shows the same values as Steckfeld, so you can edit every module from the FM-1 without opening the programmer. The hacker crews get their own screens on the FM-1 too.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2-1
- update to Wed Dec 30 2026-1