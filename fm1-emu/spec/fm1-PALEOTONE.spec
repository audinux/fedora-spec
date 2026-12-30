# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-PALEOTONE.webp

Name: fm1-PALEOTONE
Version: 2.8.9
Release: 1%{?dist}
Summary: Prehistoric synth firmware on the SLOOP groovebox: six tracks, SAURUS calls from twenty creatures, ROAR drones and war drums, 200+ sounds with dinosaur and western names in a sound browser, twelve ready-made sets, a demo song. The STRATA interface: bone and ochre on black, big text everywhere.
License: GPL-3.0
URL: https://github.com/fantasmoslam/Paleotone
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/paleotone-2.8.9.fwsc

%description
Prehistoric synth firmware on the SLOOP groovebox: six tracks, SAURUS calls from twenty creatures, ROAR drones and war drums, 200+ sounds with dinosaur and western names in a sound browser, twelve ready-made sets, a demo song. The STRATA interface: bone and ochre on black, big text everywhere.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 2.8.9-1
- update to Wed Dec 30 2026-1