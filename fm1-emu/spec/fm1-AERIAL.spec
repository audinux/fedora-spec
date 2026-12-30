# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-AERIAL.webp

Name: fm1-AERIAL
Version: 0.3.1
Release: 1%{?dist}
Summary: A synth the Wi-Fi in the air plays: radio readings through a mod matrix choose notes in a scale or chord on a clock. Throw new sounds with one button, keep 27 presets, sync to MIDI clock.
License: GPL-3.0
URL: https://github.com/ejtb76/aerial
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/aerial-0.3.1.fwsc

%description
A synth the Wi-Fi in the air plays: radio readings through a mod matrix choose notes in a scale or chord on a clock. Throw new sounds with one button, keep 27 presets, sync to MIDI clock.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.3.1-1
- update to Wed Dec 30 2026-1