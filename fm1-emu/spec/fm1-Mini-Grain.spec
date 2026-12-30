# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Mini-Grain.webp

Name: fm1-Mini-Grain
Version: 1.0.0
Release: 1%{?dist}
Summary: A granular synth on your FM-1: two polyphonic granular parts plus a drone and a pad, each with a filter, two LFOs and its own step sequencer, into a shared ping-pong delay and plate reverb. Seven sample generators, your own samples sent over USB from a web page, 16 presets, and USB and TRS MIDI…
License: GPL-3.0
URL: https://github.com/eldontyrellcorp/Mini-Grain
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/minigrain-1.0.0.fwsc

%description
A granular synth on your FM-1: two polyphonic granular parts plus a drone and a pad, each with a filter, two LFOs and its own step sequencer, into a shared ping-pong delay and plate reverb. Seven sample generators, your own samples sent over USB from a web page, 16 presets, and USB and TRS MIDI…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.0-1
- update to Wed Dec 30 2026-1