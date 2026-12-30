# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-STaR_FLEURX.webp

Name: fm1-STaR_FLEURX
Version: 1.5.0
Release: 1%{?dist}
Summary: A sci-fi synth built around the ST@R•FL€X album. 112 sounds in eight track banks, a choir, a drum kit, a four-layer looper with a demo from every song, a mode that teaches you the riffs, and a screen where your notes fly the ship, fight Monstro or set off a supernova.
License: MPL-2.0
URL: https://github.com/markstez05/starflex-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/strflx-1.5.0.fwsc

%description
A sci-fi synth built around the ST@R•FL€X album. 112 sounds in eight track banks, a choir, a drum kit, a four-layer looper with a demo from every song, a mode that teaches you the riffs, and a screen where your notes fly the ship, fight Monstro or set off a supernova.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.5.0-1
- update to Wed Dec 30 2026-1