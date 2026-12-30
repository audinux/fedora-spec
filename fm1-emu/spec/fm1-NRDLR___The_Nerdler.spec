# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-NRDLR___The_Nerdler.webp

Name: fm1-NRDLR___The_Nerdler
Version: 1.0.0
Release: 1%{?dist}
Summary: A generative drone synthesizer for the M-VAVE FM-1. Explore a moving mathematical field with bounded trigonometric voices, synchronized keybed animation, MIDI gating, and Bit Crusher, Killer Filter, and Tremolo effects.
License: MPL-2.0
URL: https://github.com/BridgeTech-Agent-Lab/nrdlr
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/nrdlr-1.0.0.fwsc

%description
A generative drone synthesizer for the M-VAVE FM-1. Explore a moving mathematical field with bounded trigonometric voices, synchronized keybed animation, MIDI gating, and Bit Crusher, Killer Filter, and Tremolo effects.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.0-1
- update to Wed Dec 30 2026-1