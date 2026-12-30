# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Lowrey_FM.webp

Name: fm1-Lowrey_FM
Version: 1.3
Release: 1.beta%{?dist}
Summary: A Lowrey home-organ firmware: the Lowrey, THRIFT and GLITCH organ banks, a Farfisa Compact (after Combo Model F) and a Hammond in an organs mode, SHAPES, a sampled xylophone, a Pocket Piano bank and OMNI, an Omnichord with a strum plate, plus a rhythm unit with built-in beats, a Volca-style drum…
License: GPL-3.0
URL: https://github.com/dialAdrone/Lowrey-FM-v-1.0
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/lowreyfmv11-1.3-beta.fwsc

%description
A Lowrey home-organ firmware: the Lowrey, THRIFT and GLITCH organ banks, a Farfisa Compact (after Combo Model F) and a Hammond in an organs mode, SHAPES, a sampled xylophone, a Pocket Piano bank and OMNI, an Omnichord with a strum plate, plus a rhythm unit with built-in beats, a Volca-style drum…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3-1.beta
- update to Wed Dec 30 2026-1