# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Ambient.webp

Name: fm1-Ambient
Version: 0.1.1
Release: 1%{?dist}
Summary: Slow, generative ambient soundscapes for meditation and quiet listening. It plays by itself while you steer: 48 patches, 23 modes, 13 note patterns, two filters, echo, long reverbs and binaural beats. Sound through the speaker, headphones, USB or Bluetooth.
License: GPL-3.0
URL: https://github.com/hatandspecs/generative-ambient-fm1-firmware
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/ambient-0.1.1.fwsc

%description
Slow, generative ambient soundscapes for meditation and quiet listening. It plays by itself while you steer: 48 patches, 23 modes, 13 note patterns, two filters, echo, long reverbs and binaural beats. Sound through the speaker, headphones, USB or Bluetooth.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.1-1
- update to Wed Dec 30 2026-1