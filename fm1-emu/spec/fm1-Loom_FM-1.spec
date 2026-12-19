# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer

Name: fm1-Loom_FM-1
Version: 1.8.9.1
Release: 1%{?dist}
Summary: Four synth and sampler tracks and a drum track on 14 engines, among them wavetable, 6-op FM, tape scrub, granular and a slicer; a 64-step sequencer, a chord progression generator, macros and sidechain ducking.
License: GPL-3.0
URL: https://github.com/Co-oscillator/Loom-FM-1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/loomfm1-1.8.9.1.fwsc

%description
Four synth and sampler tracks and a drum track on 14 engines, among them wavetable, 6-op FM, tape scrub, granular and a slicer; a 64-step sequencer, a chord progression generator, macros and sidechain ducking.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sat Dec 19 2026 Yann Collette <ycollette.nospam@free.fr> - 1.8.9.1-1
- update to Sat Dec 19 2026-1