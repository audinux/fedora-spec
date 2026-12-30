# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-KALK.webp

Name: fm1-KALK
Version: 0.8.1
Release: 1%{?dist}
Summary: A Limelite-style beat composer on a lime-slice screen: five voices, 8 dark/techno/glitch kits and random kits, patterns and chains, 127 remixes, a gate lane, an XY effect you can record, an animated crusher, tape delay, reverb and a perc that follows your drums' pitch.
License: GPL-3.0
URL: https://github.com/ShadyBaklawa/kalk-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/kalk-0.8.1.fwsc

%description
A Limelite-style beat composer on a lime-slice screen: five voices, 8 dark/techno/glitch kits and random kits, patterns and chains, 127 remixes, a gate lane, an XY effect you can record, an animated crusher, tape delay, reverb and a perc that follows your drums' pitch.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.8.1-1
- update to Wed Dec 30 2026-1