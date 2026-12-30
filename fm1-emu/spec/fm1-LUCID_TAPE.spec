# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-LUCID_TAPE.webp

Name: fm1-LUCID_TAPE
Version: 0.1
Release: 1%{?dist}
Summary: A dream-tape sampler. Play six kits of homemade sounds and ten in-key instruments, catch them on a 9-second tape loop, then bend it: backwards, slower, chopped, repeated, frozen into a cloud, worn away. A paper collage face sleeps, dreams and changes with everything you do.
License: GPL-3.0
URL: https://github.com/PonkFM/lucid-tape
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/lucidtape-0.1.fwsc

%description
A dream-tape sampler. Play six kits of homemade sounds and ten in-key instruments, catch them on a 9-second tape loop, then bend it: backwards, slower, chopped, repeated, frozen into a cloud, worn away. A paper collage face sleeps, dreams and changes with everything you do.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1-1
- update to Wed Dec 30 2026-1