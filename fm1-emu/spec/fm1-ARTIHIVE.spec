# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-ARTIHIVE.webp

Name: fm1-ARTIHIVE
Version: 2.0.7
Release: 1%{?dist}
Summary: Eight-voice experimental drone and polyphonic FM synthesizer with four interacting pairs, Hyper LFO, stereo motion, dual modulated delay and STEP sequencing. Artistically inspired by SOMA LYRA-8. IMPORTANT: After startup, there will be no sound until PLAY is pressed for the first time.
License: GPL-3.0
URL: https://github.com/KHAVld/ARTIHIVE
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/artihive-2.0.7.fwsc

%description
Eight-voice experimental drone and polyphonic FM synthesizer with four interacting pairs, Hyper LFO, stereo motion, dual modulated delay and STEP sequencing. Artistically inspired by SOMA LYRA-8. IMPORTANT: After startup, there will be no sound until PLAY is pressed for the first time.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 2.0.7-1
- update to Wed Dec 30 2026-1