# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-FNTSMG-1.webp

Name: fm1-FNTSMG-1
Version: 0.11
Release: 1%{?dist}
Summary: An 8-track groovebox with 26 engines (25 synthesized in code, plus SAMPLE), any engine on any track. 32-step sequencer, 16 patterns, locks, conditions, ratchets, arpeggiator, strummed chords, ADSR. 16 tempo-synced FX, 8-channel USB audio, MIDI in and out. Menus in English, Spanish or Portuguese.
License: GPL-3.0
URL: https://github.com/fantasmogenesis/fntsmg-1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fntsmg1-0.11.fwsc

%description
An 8-track groovebox with 26 engines (25 synthesized in code, plus SAMPLE), any engine on any track. 32-step sequencer, 16 patterns, locks, conditions, ratchets, arpeggiator, strummed chords, ADSR. 16 tempo-synced FX, 8-channel USB audio, MIDI in and out. Menus in English, Spanish or Portuguese.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.11-1
- update to Wed Dec 30 2026-1