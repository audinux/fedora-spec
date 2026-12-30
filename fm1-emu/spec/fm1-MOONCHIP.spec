# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-MOONCHIP.webp

Name: fm1-MOONCHIP
Version: 2.1.0
Release: 1%{?dist}
Summary: 8-Bit & 16-Bit Chiptune groovebox firmware for M-VAVE FM-1 (FM-1_708) with 4 tracks (LFSR Chip Drums, 4-Bit Tri/PWM Bass, Fast 60Hz Pulse Arp, SID/FM Chip Lead), 72 presets, 27-key CHOP, and 16-bar Arcade Auto-Mix.
License: GPL-3.0
URL: https://github.com/guilhermeprimata/moonchip
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/moonchip-2.1.0.fwsc

%description
8-Bit & 16-Bit Chiptune groovebox firmware for M-VAVE FM-1 (FM-1_708) with 4 tracks (LFSR Chip Drums, 4-Bit Tri/PWM Bass, Fast 60Hz Pulse Arp, SID/FM Chip Lead), 72 presets, 27-key CHOP, and 16-bar Arcade Auto-Mix.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 2.1.0-1
- update to Wed Dec 30 2026-1