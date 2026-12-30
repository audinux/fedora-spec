# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-SEQ-1.webp

Name: fm1-SEQ-1
Version: 0.4.1
Release: 1%{?dist}
Summary: Flagship compositional MIDI sequencer packed into an FM-1: 16 polymetric tracks, P-locks, M8 tables, Tonnetz & Diatonic orchestration, 7 generators, 12 MIDI FX & LFO matrix.
License: GPL-3.0
URL: https://github.com/PaoloQuaranta/SEQ-1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/seq1-0.4.1.fwsc

%description
Flagship compositional MIDI sequencer packed into an FM-1: 16 polymetric tracks, P-locks, M8 tables, Tonnetz & Diatonic orchestration, 7 generators, 12 MIDI FX & LFO matrix.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.4.1-1
- update to Wed Dec 30 2026-1