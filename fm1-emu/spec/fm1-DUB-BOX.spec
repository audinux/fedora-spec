# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-DUB-BOX.webp

Name: fm1-DUB-BOX
Version: 1.0.9
Release: 1%{?dist}
Summary: A dub station for the M-VAVE FM-1: the USB/BT audio router with sloop-DUB's dub modules on top — a dub siren, a tape echo, a bipolar DJ filter and a four-band isolator, each page's four settings on K1-K4, the black keys as the live performance: the eighth turns the dub on and off, the ninth and…
License: MPL-2.0
URL: https://github.com/altessproduction/DUB-BOX-FM1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/dubbox-1.0.9.fwsc

%description
A dub station for the M-VAVE FM-1: the USB/BT audio router with sloop-DUB's dub modules on top — a dub siren, a tape echo, a bipolar DJ filter and a four-band isolator, each page's four settings on K1-K4, the black keys as the live performance: the eighth turns the dub on and off, the ninth and…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.9-1
- update to Wed Dec 30 2026-1