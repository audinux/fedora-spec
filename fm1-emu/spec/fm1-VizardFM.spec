# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-VizardFM.webp

Name: fm1-VizardFM
Version: 1.0.2
Release: 1%{?dist}
Summary: Audio-reactive visual synthesizer firmware with 9 built-in engines, 28 palettes, 15 white-key VJ effects, CPU1 dual-core rendering, USB-C audio/MIDI host, 3.5 mm TRS & BLE MIDI IN, plus a self-hosted browser companion over USB Ethernet (CDC-NCM), Wi-Fi, or WebMIDI.
License: MPL-2.0
URL: https://github.com/grownseed/vizardfm
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/vizardfm-1.0.2.fwsc

%description
Audio-reactive visual synthesizer firmware with 9 built-in engines, 28 palettes, 15 white-key VJ effects, CPU1 dual-core rendering, USB-C audio/MIDI host, 3.5 mm TRS & BLE MIDI IN, plus a self-hosted browser companion over USB Ethernet (CDC-NCM), Wi-Fi, or WebMIDI.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.2-1
- update to Wed Dec 30 2026-1