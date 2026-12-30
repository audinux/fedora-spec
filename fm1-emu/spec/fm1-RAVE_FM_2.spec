# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-RAVE_FM_2.webp

Name: fm1-RAVE_FM_2
Version: 2.0
Release: 1%{?dist}
Summary: Early hardcore groovebox: 6 tracks (kick, break, 909, bass, lead, stab), 108 hardcore kicks, sliced breaks, rave leads and hoovers, 4 patterns, song mode and live FX on the keys: risers, drops, rolls, filters, mutes, tape stop.
License: GPL-3.0
URL: https://github.com/MorrisKraken/ravefm2
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/ravefm2-2.0.fwsc

%description
Early hardcore groovebox: 6 tracks (kick, break, 909, bass, lead, stab), 108 hardcore kicks, sliced breaks, rave leads and hoovers, 4 patterns, song mode and live FX on the keys: risers, drops, rolls, filters, mutes, tape stop.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 2.0-1
- update to Wed Dec 30 2026-1