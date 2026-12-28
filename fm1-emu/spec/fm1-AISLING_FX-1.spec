# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# fm1-AISLING_FX-1.webp

Name: fm1-AISLING_FX-1
Version: 1.2
Release: 1%{?dist}
Summary: Guitar effects from an FM-1. A guitar, any sound a computer plays, or a microphone on a USB sound card goes in over USB and comes out of its socket through AISLING's live effects: reverb, shimmer, echo, phaser, drive, crush and more, held by key or CC. Knobs set the filter, sends and dry.
License: GPL-3.0
URL: https://github.com/stephencummins/fx1-aisling
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/aislingfx1-1.2.fwsc

%description
Guitar effects from an FM-1. A guitar, any sound a computer plays, or a microphone on a USB sound card goes in over USB and comes out of its socket through AISLING's live effects: reverb, shimmer, echo, phaser, drive, crush and more, held by key or CC. Knobs set the filter, sends and dry.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Mon Dec 28 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2-1
- update to Mon Dec 28 2026-1