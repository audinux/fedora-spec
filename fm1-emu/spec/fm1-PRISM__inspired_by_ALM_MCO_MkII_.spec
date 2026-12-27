# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# fm1-PRISM__inspired_by_ALM_MCO_MkII_.webp

Name: fm1-PRISM__inspired_by_ALM_MCO_MkII_
Version: 1.3
Release: 1%{?dist}
Summary: Eight synth engines inspired by legendary 80s and 90s synths: wavetable, supersaw, VA, FM, additive, 8-bit chip, chip arp, talking formant. 16 one-key chords or 4-voice poly, delay, reverb or shimmer, arp, 8 patterns. Chord idea inspired by the ALM Busy Circuits MCO MkII (not affiliated with ALM).
License: GPL-3.0
URL: https://github.com/shipbuilding/prism-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/prism-1.3.fwsc

%description
Eight synth engines inspired by legendary 80s and 90s synths: wavetable, supersaw, VA, FM, additive, 8-bit chip, chip arp, talking formant. 16 one-key chords or 4-voice poly, delay, reverb or shimmer, arp, 8 patterns. Chord idea inspired by the ALM Busy Circuits MCO MkII (not affiliated with ALM).

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sun Dec 27 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3-1
- update to Sun Dec 27 2026-1