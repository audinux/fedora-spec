# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-DRONE.webp

Name: fm1-DRONE
Version: 1.2
Release: 1%{?dist}
Summary: A dark ambient drone synthesizer. Nine engines: swarms of detuned oscillators, layers, resonators, a choir, grains cut live from what the others play, and more. They run into a reverb from 1.5 seconds to for ever with FREEZE. Keys latch, so a chord stands while you shape it.
License: GPL-3.0
URL: https://github.com/MatejGyarfas/drone-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/drne-1.2.fwsc

%description
A dark ambient drone synthesizer. Nine engines: swarms of detuned oscillators, layers, resonators, a choir, grains cut live from what the others play, and more. They run into a reverb from 1.5 seconds to for ever with FREEZE. Keys latch, so a chord stands while you shape it.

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