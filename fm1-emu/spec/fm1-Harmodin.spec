# Status: active
# Tag: Firmware, Chords
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Harmodin.webp

Name: fm1-Harmodin
Version: 0.38.1
Release: 1%{?dist}
Summary: Chord sequencer and synth. Write a chord grid, let ChordGPT suggest chords in 9 styles, play them with a euclidean sequencer, arpeggiator and chord-follow bass on 3 DX7 voices. 24 live PUNCH IN effects, 8 song memories, USB audio, Bluetooth MIDI, Big Screen. English or French.
License: GPL-3.0
URL: https://github.com/rod001-cmd/Harmodin
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/harmodin-0.38.1.fwsc

%description
Chord sequencer and synth. Write a chord grid, let ChordGPT suggest chords in 9 styles, play them with a euclidean sequencer, arpeggiator and chord-follow bass on 3 DX7 voices. 24 live PUNCH IN effects, 8 song memories, USB audio, Bluetooth MIDI, Big Screen. English or French.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.38.1-1
- update to Wed Dec 30 2026-1