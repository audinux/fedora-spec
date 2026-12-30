# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-fm1-amy.webp

Name: fm1-fm1-amy
Version: 0.1.0
Release: 1%{?dist}
Summary: A six-voice analog-style synth: AMY's emulations of the 128 Juno-60 factory patches, shaped with the AMYboard editor's patch knobs (oscillators, LFO, filter, envelopes, EQ, chorus, reverb, distortion) on eleven colour-coded pages. Plays over USB MIDI, and the AMYboard editor can edit it live.
License: GPL-3.0
URL: https://github.com/dpwe/fm1-amy
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fm1amy-0.1.0.fwsc

%description
A six-voice analog-style synth: AMY's emulations of the 128 Juno-60 factory patches, shaped with the AMYboard editor's patch knobs (oscillators, LFO, filter, envelopes, EQ, chorus, reverb, distortion) on eleven colour-coded pages. Plays over USB MIDI, and the AMYboard editor can edit it live.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.0-1
- update to Wed Dec 30 2026-1