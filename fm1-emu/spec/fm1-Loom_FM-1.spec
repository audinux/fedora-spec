# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# fm1-Loom_FM-1.webp

Name: fm1-Loom_FM-1
Version: 1.8.9.1
Release: 1%{?dist}
Summary: Five-track groovebox for the M-VAVE FM-1: 14 synth and sampler engines, a 64-step sequencer with chords, arpeggio and song chains. Android Loom USB control surface with audio pass-through, cross-track LFO routing, macros, master filter and resonance, and a tempo-linked mountain-range scope.
License: GPL-3.0
URL: https://github.com/Co-oscillator/Loom-FM-1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/loomfm1-1.8.9.1+8ff0f9c0.fwsc

%description
Five-track groovebox for the M-VAVE FM-1: 14 synth and sampler engines, a 64-step sequencer with chords, arpeggio and song chains. Android Loom USB control surface with audio pass-through, cross-track LFO routing, macros, master filter and resonance, and a tempo-linked mountain-range scope.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Mon Dec 21 2026 Yann Collette <ycollette.nospam@free.fr> - 1.8.9.1-1
- update to Mon Dec 21 2026-1