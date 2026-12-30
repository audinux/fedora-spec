# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Tandem.webp

Name: fm1-Tandem
Version: 0.1.2
Release: 1%{?dist}
Summary: Makes the FM-1 and an iPhone one instrument. The Tandem app makes the sound; the FM-1 is its keys, knobs, buttons, lights and a second screen with values and waveforms, over Bluetooth or USB. The app is coming soon. Until then the FM-1 only shows its start screen.
License: MPL-2.0
URL: https://github.com/DPangerl/tandem-firmware
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/tandem-0.1.2.fwsc

%description
Makes the FM-1 and an iPhone one instrument. The Tandem app makes the sound; the FM-1 is its keys, knobs, buttons, lights and a second screen with values and waveforms, over Bluetooth or USB. The app is coming soon. Until then the FM-1 only shows its start screen.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.2-1
- update to Wed Dec 30 2026-1