# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Loom_FM-1.webp

Name: fm1-Loom_FM-1
Version: 1.8.9.2
Release: 1%{?dist}
Summary: Five-track groovebox for the M-VAVE FM-1: 14 synth and sampler engines, a 64-step sequencer with chords, arpeggio, per-track probability macros and song chains, plus blank-slot init projects. Android Loom USB control surface with audio pass-through, cross-track LFO routing, macros, master filter…
License: GPL-3.0
URL: https://github.com/Co-oscillator/Loom-FM-1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/loomfm1-1.8.9.2.fwsc

%description
Five-track groovebox for the M-VAVE FM-1: 14 synth and sampler engines, a 64-step sequencer with chords, arpeggio, per-track probability macros and song chains, plus blank-slot init projects. Android Loom USB control surface with audio pass-through, cross-track LFO routing, macros, master filter…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.8.9.2-1
- update to Wed Dec 30 2026-1