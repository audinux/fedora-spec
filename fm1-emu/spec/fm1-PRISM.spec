# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# fm1-PRISM.webp

Name: fm1-PRISM
Version: 1.1
Release: 1%{?dist}
Summary: A chord voice for modular rigs, after 90s/00s digital synths: seven engines (wavetable, supersaw, VA, FM, additive, 8-bit chip, chip arp), chords or 4-voice poly, a filter, mod matrix, 7 LFO shapes, arp with latch, 8 sequencer patterns and a hot MOD output level for Eurorack.
License: GPL-3.0
URL: https://github.com/shipbuilding/prism-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/prism-1.1.fwsc

%description
A chord voice for modular rigs, after 90s/00s digital synths: seven engines (wavetable, supersaw, VA, FM, additive, 8-bit chip, chip arp), chords or 4-voice poly, a filter, mod matrix, 7 LFO shapes, arp with latch, 8 sequencer patterns and a hot MOD output level for Eurorack.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Mon Dec 21 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1-1
- update to Mon Dec 21 2026-1