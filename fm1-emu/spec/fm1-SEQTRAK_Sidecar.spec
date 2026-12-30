# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-SEQTRAK_Sidecar.webp

Name: fm1-SEQTRAK_Sidecar
Version: 0.18.0
Release: 1%{?dist}
Summary: Turns the FM-1 into a hands-on controller for the Yamaha SEQTRAK: mute the 11 tracks on the black keys, mix, play and edit sounds, copy patterns, all with names and values on screen. It makes no sound of its own: you need a SEQTRAK, connected by USB-C.
License: MPL-2.0
URL: https://github.com/VNAelectro/seqtrak-sidecar
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/seqtraksidecar-0.18.0.fwsc

%description
Turns the FM-1 into a hands-on controller for the Yamaha SEQTRAK: mute the 11 tracks on the black keys, mix, play and edit sounds, copy patterns, all with names and values on screen. It makes no sound of its own: you need a SEQTRAK, connected by USB-C.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.18.0-1
- update to Wed Dec 30 2026-1