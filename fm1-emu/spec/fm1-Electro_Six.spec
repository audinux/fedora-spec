# Status: active
# Tag: Firmware, Drum
# Type: FM1
# Category: Synthesizer
# fm1-Electro_Six.webp

Name: fm1-Electro_Six
Version: 0.20.5
Release: 1%{?dist}
Summary: A six-voice drum synthesizer and 64-step sequencer for the M-VAVE FM-1. Morph wavetables with independent envelopes, explore twelve kits and grooves, and record the stereo mix and six individual tracks over USB.
License: GPL-3.0
URL: https://github.com/hexcode-records/Electro-SIx
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/electrosix-0.20.5.fwsc

%description
A six-voice drum synthesizer and 64-step sequencer for the M-VAVE FM-1. Morph wavetables with independent envelopes, explore twelve kits and grooves, and record the stereo mix and six individual tracks over USB.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sat Dec 19 2026 Yann Collette <ycollette.nospam@free.fr> - 0.20.5-1
- update to Sat Dec 19 2026-1