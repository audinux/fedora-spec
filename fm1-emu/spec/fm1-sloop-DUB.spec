# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-sloop-DUB.webp

Name: fm1-sloop-DUB
Version: 1.8
Release: 1%{?dist}
Summary: a four-band isolator with mute bands, a bipolar DJ filter, per-track echo throws, a tape echo and a siren voice. The bank: 180 genre presets, 38 kits and all 75 riddims of the Riddim Collection grid (African Beat, Real Rock, Sleng Teng), each loading its four patterns: bass, skank, the rest, drums.
License: GPL-3.0
URL: https://github.com/altessproduction/sloop-dub-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/sloopdub-1.8.fwsc

%description
a four-band isolator with mute bands, a bipolar DJ filter, per-track echo throws, a tape echo and a siren voice. The bank: 180 genre presets, 38 kits and all 75 riddims of the Riddim Collection grid (African Beat, Real Rock, Sleng Teng), each loading its four patterns: bass, skank, the rest, drums.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.8-1
- update to Wed Dec 30 2026-1