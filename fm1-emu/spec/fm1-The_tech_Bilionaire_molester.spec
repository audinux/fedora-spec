# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-The_tech_Bilionaire_molester.webp

Name: fm1-The_tech_Bilionaire_molester
Version: 9.9.7
Release: 1%{?dist}
Summary: A noise-drenched groovebox for the FM-1: a sampler with 15 hits, a sub synth, six distortion circuits, four reverbs, a GLITCH slicer, two LFOs and a sequencer (up to 128 steps) saved with each of 15 presets. Push VIOLENCE and the face on screen rots.
License: GPL-3.0
URL: https://github.com/Casabonitaproductions/the-tech-bilionaire-molester
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/thetechbilionairemoleste-9.9.7.fwsc

%description
A noise-drenched groovebox for the FM-1: a sampler with 15 hits, a sub synth, six distortion circuits, four reverbs, a GLITCH slicer, two LFOs and a sequencer (up to 128 steps) saved with each of 15 presets. Push VIOLENCE and the face on screen rots.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 9.9.7-1
- update to Wed Dec 30 2026-1