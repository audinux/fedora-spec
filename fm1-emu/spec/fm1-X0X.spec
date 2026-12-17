# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer

Name: fm1-X0X
Version: 1.3.1
Release: 1%{?dist}
Summary: A groovebox: 909 and 808 drums, two 303s with TB-3PO, a breakbeat generator and song mode.
License: GPL-3.0
URL: https://github.com/charlesvestal/fm1-x0x
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/x0x-1.3.1.fwsc

%description
A groovebox: 909 and 808 drums, two 303s with TB-3PO, a breakbeat generator and song mode.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.1-1
- update to Thu Dec 17 2026-1