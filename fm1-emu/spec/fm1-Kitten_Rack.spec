# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Kitten_Rack.webp

Name: fm1-Kitten_Rack
Version: 1.5.1
Release: 1%{?dist}
Summary: A Eurorack-style modular synth: 57 modules (VCOs, a chord VCO with arpeggiator, a Moog-style ladder, a Moog 960-style sequencer that plays your voices, a low pass gate, Turing, Marbles, chaos, effects) patched with cables on the FM-1 itself, a 64-step sequencer with live recording, 33 factory…
License: GPL-3.0
URL: https://github.com/BlackKittenDevices/kitten-rack
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/kittenrack-1.5.1.fwsc

%description
A Eurorack-style modular synth: 57 modules (VCOs, a chord VCO with arpeggiator, a Moog-style ladder, a Moog 960-style sequencer that plays your voices, a low pass gate, Turing, Marbles, chaos, effects) patched with cables on the FM-1 itself, a 64-step sequencer with live recording, 33 factory…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.5.1-1
- update to Wed Dec 30 2026-1