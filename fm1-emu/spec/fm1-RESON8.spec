# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-RESON8.webp

Name: fm1-RESON8
Version: 1.0.2
Release: 1%{?dist}
Summary: A hybrid 8-track drum and synth computer. Eight synthesized drum engines, or six plus a mono and a 3-voice poly synth, with a 64-step sequencer, patterns and song mode, two global envelopes, mutation, effects with mastering presets, MIDI per track and USB audio as a stereo mix or 8 dry tracks.
License: GPL-3.0
URL: https://github.com/qu0ne/RESON8
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/reson8-1.0.2.fwsc

%description
A hybrid 8-track drum and synth computer. Eight synthesized drum engines, or six plus a mono and a 3-voice poly synth, with a 64-step sequencer, patterns and song mode, two global envelopes, mutation, effects with mastering presets, MIDI per track and USB audio as a stereo mix or 8 dry tracks.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.2-1
- update to Wed Dec 30 2026-1