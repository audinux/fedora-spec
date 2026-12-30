# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-SOEDOKU_--_ORBIT_x_TRIBE.webp

Name: fm1-SOEDOKU_--_ORBIT_x_TRIBE
Version: 0.25.1
Release: 1.experimental%{?dist}
Summary: My experimental underground groovebox for hardtek, tribe and gabber. Featuring 47 engine models, 144 factory presets, 10 tracks, live performance FX, chord ARP and experimental sound design.
License: GPL-3.0
URL: https://github.com/soedoku1312/soedoku-fm1-public
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/soedokuorbittribe-0.25.1-experimental.fwsc

%description
My experimental underground groovebox for hardtek, tribe and gabber. Featuring 47 engine models, 144 factory presets, 10 tracks, live performance FX, chord ARP and experimental sound design.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.25.1-1.experimental
- update to Wed Dec 30 2026-1