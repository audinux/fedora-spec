# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-AISLING_FX-1.webp

Name: fm1-AISLING_FX-1
Version: 1.1
Release: 1%{?dist}
Summary: Guitar effects from an FM-1. A guitar, or any sound a computer plays, goes in over USB and comes out of its socket through AISLING's live effects: reverb, shimmer, echo, phaser, drive, crush and more, held by key or CC. Knobs set the filter, sends and dry.
License: GPL-3.0
URL: https://github.com/stephencummins/fx1-aisling
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/aislingfx1-1.1.fwsc

%description
Guitar effects from an FM-1. A guitar, or any sound a computer plays, goes in over USB and comes out of its socket through AISLING's live effects: reverb, shimmer, echo, phaser, drive, crush and more, held by key or CC. Knobs set the filter, sends and dry.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1-1
- update to Thu Dec 17 2026-1