# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-ObsSynth_FM-1.webp

Name: fm1-ObsSynth_FM-1
Version: 0.2.0
Release: 1%{?dist}
Summary: A four-voice synthesizer: two oscillators per voice, each STD (8 waves), SUPER (7 detuned saws, squares, triangles or sines), WT or GRAIN; a 12/24 dB multimode filter, two ADSRs, two LFOs, unison, delay, reverb and chorus. 16 factory presets, 16 of yours. Play it in the browser first.
License: GPL-3.0
URL: https://github.com/orianbsilva/obssynth-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/obssynthfm1-0.2.0.fwsc

%description
A four-voice synthesizer: two oscillators per voice, each STD (8 waves), SUPER (7 detuned saws, squares, triangles or sines), WT or GRAIN; a 12/24 dB multimode filter, two ADSRs, two LFOs, unison, delay, reverb and chorus. 16 factory presets, 16 of yours. Play it in the browser first.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.2.0-1
- update to Wed Dec 30 2026-1