# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-LISSAJOUS__inspired_by_Buchla_.webp

Name: fm1-LISSAJOUS__inspired_by_Buchla_
Version: 1.0
Release: 1%{?dist}
Summary: A complex oscillator you can see: two oscillators bend each other, and the screen draws the figure they make. Wave folding, a low-pass gate, two function generators, controlled chance and 32 patch pins, plus arp, sequencer and effects. Inspired by Buchla's instruments; not affiliated with Buchla.
License: GPL-3.0
URL: https://github.com/shipbuilding/lissajous-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/lissajous-1.0.fwsc

%description
A complex oscillator you can see: two oscillators bend each other, and the screen draws the figure they make. Wave folding, a low-pass gate, two function generators, controlled chance and 32 patch pins, plus arp, sequencer and effects. Inspired by Buchla's instruments; not affiliated with Buchla.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0-1
- update to Wed Dec 30 2026-1