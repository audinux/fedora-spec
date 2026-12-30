# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-DSB_FM-1.webp

Name: fm1-DSB_FM-1
Version: 1.0.1
Release: 1.beta%{?dist}
Summary: A sampling beat machine for hip-hop and R&B. Record 12 seconds over USB, chop it across the keys, add drums, bass and chords that follow the sample's key, then build patterns and a song. Scratch moves, tube, space and pump effects, and MIDI clock sync with HS-DSB on the Akai MPC Sample.
License: GPL-3.0
URL: https://github.com/hmukhwana/dsb-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/dsbfm1-1.0.1-beta.fwsc

%description
A sampling beat machine for hip-hop and R&B. Record 12 seconds over USB, chop it across the keys, add drums, bass and chords that follow the sample's key, then build patterns and a song. Scratch moves, tube, space and pump effects, and MIDI clock sync with HS-DSB on the Akai MPC Sample.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.1-1.beta
- update to Wed Dec 30 2026-1