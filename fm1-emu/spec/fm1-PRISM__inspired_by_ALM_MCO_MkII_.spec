# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-PRISM__inspired_by_ALM_MCO_MkII_.webp

Name: fm1-PRISM__inspired_by_ALM_MCO_MkII_
Version: 2.0.1
Release: 1%{?dist}
Summary: Twelve engines inspired by 80s and 90s synths: PPG/Waldorf wavetable, Roland JP-8000 supersaw, VA, FM, Kawai K5, C64 chip, formant, pluck, bell, bow, pipe. One-key chords or 4-voice poly, 6 filters, 9 effects, arp, generative sequencer. Chords inspired by ALM MCO MkII. Not affiliated with makers.
License: GPL-3.0
URL: https://github.com/shipbuilding/prism-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/prism-2.0.1.fwsc

%description
Twelve engines inspired by 80s and 90s synths: PPG/Waldorf wavetable, Roland JP-8000 supersaw, VA, FM, Kawai K5, C64 chip, formant, pluck, bell, bow, pipe. One-key chords or 4-voice poly, 6 filters, 9 effects, arp, generative sequencer. Chords inspired by ALM MCO MkII. Not affiliated with makers.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 2.0.1-1
- update to Wed Dec 30 2026-1