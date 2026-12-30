# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-KMEN.webp

Name: fm1-KMEN
Version: 1.0
Release: 1.1.13%{?dist}
Summary: A tekno groovebox that plays the moment you switch it on. Hold one key and the tension climbs, let go and the drop lands. Eight tracks, a kick on four knobs, dice for new grooves from 142 to 195 BPM, sixteen drops, scenes that melt into each other, and an antlered skeleton that dances to it all.
License: MPL-2.0
URL: https://github.com/oliverstej-ux/kmen-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/kmen-1.0-1.13.fwsc

%description
A tekno groovebox that plays the moment you switch it on. Hold one key and the tension climbs, let go and the drop lands. Eight tracks, a kick on four knobs, dice for new grooves from 142 to 195 BPM, sixteen drops, scenes that melt into each other, and an antlered skeleton that dances to it all.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0-1.1.13
- update to Wed Dec 30 2026-1