# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-AISLING_FX-1.webp

Name: fm1-AISLING_FX-1
Version: 2.0
Release: 1%{?dist}
Summary: Eight effects pedals in an FM-1. A guitar, a harp, a microphone on a USB sound card, or any sound a computer plays goes in over USB and out of its socket through reverb and wah, a held chord, chorus, fuzz, tape echo, synths, stutters or panpipes. Chain up to four; keep six presets.
License: GPL-3.0
URL: https://github.com/stephencummins/fx1-aisling
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/aislingfx1-2.0.fwsc

%description
Eight effects pedals in an FM-1. A guitar, a harp, a microphone on a USB sound card, or any sound a computer plays goes in over USB and out of its socket through reverb and wah, a held chord, chorus, fuzz, tape echo, synths, stutters or panpipes. Chain up to four; keep six presets.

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