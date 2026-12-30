# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-FM-202.webp

Name: fm1-FM-202
Version: 0.5
Release: 1%{?dist}
Summary: A mono synth with a two-channel step sequencer, modelled on the Roland MC-202. Saw, pulse and sub go into a self-oscillating 24 dB filter. 2,600 steps with their own length, gate, accent and slide: write them, play them live or tap the rhythm. 32 factory sounds, 32 of your own, 8 tapes for songs.
License: GPL-3.0
URL: https://github.com/onlineOften/fm-202
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fm202-1_133202.fwsc

%description
A mono synth with a two-channel step sequencer, modelled on the Roland MC-202. Saw, pulse and sub go into a self-oscillating 24 dB filter. 2,600 steps with their own length, gate, accent and slide: write them, play them live or tap the rhythm. 32 factory sounds, 32 of your own, 8 tapes for songs.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.5-1
- update to Wed Dec 30 2026-1