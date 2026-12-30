# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Blues_Box.webp

Name: fm1-Blues_Box
Version: 2.4.2
Release: 1%{?dist}
Summary: Live 3-piece blues, funk & jazz backing band for the FM-1. Sampled grand piano, B3 organ, real bass, jazz drums, sax & guitar; 13 forms (minor/jazz/Dorian/Andalusian/16-bar), 9 lead scales (Combo/Harmonic Minor/Byzantine/Smart), 26 grooves, 30 bass lines, 18 keys styles, 2-slot 15-FX lead…
License: GPL-3.0
URL: https://github.com/provostprovost/blues
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/bluesbox-2.4.2.fwsc

%description
Live 3-piece blues, funk & jazz backing band for the FM-1. Sampled grand piano, B3 organ, real bass, jazz drums, sax & guitar; 13 forms (minor/jazz/Dorian/Andalusian/16-bar), 9 lead scales (Combo/Harmonic Minor/Byzantine/Smart), 26 grooves, 30 bass lines, 18 keys styles, 2-slot 15-FX lead…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 2.4.2-1
- update to Wed Dec 30 2026-1