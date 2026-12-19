# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# fm1-SEQ-1.webp

Name: fm1-SEQ-1
Version: 0.3.1
Release: 1%{?dist}
Summary: 16-track polymetric MIDI sequencer for USB, BLE and DIN. Hold-step P-locks, 7 non-destructive generators (Euclid, Bells, Grammar, Schillinger, Tonnetz, Counterpoint, Reich), Tonnetz conductor, 14 MIDI FX, LFO mod matrix, M8 tables and 16 save banks.
License: GPL-3.0
URL: https://github.com/PaoloQuaranta/SEQ-1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/seq1-0.3.1.fwsc

%description
16-track polymetric MIDI sequencer for USB, BLE and DIN. Hold-step P-locks, 7 non-destructive generators (Euclid, Bells, Grammar, Schillinger, Tonnetz, Counterpoint, Reich), Tonnetz conductor, 14 MIDI FX, LFO mod matrix, M8 tables and 16 save banks.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sat Dec 19 2026 Yann Collette <ycollette.nospam@free.fr> - 0.3.1-1
- update to Sat Dec 19 2026-1