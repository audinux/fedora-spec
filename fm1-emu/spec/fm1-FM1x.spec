# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-FM1x.webp

Name: fm1-FM1x
Version: 1.1
Release: 1%{?dist}
Summary: A ten-voice virtual analog synth in the spirit of late-90s analog modelling keyboards: two oscillators with sync, FM and ring mod, six filter types, two scenes that morph, a drawn four-track EG, arp and step sequencer. 32 warm, worn sounds: tape pads, sub basses, airy leads, arps.
License: GPL-3.0
URL: https://github.com/onlineOften/FM1x
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fm1x-1.1.fwsc

%description
A ten-voice virtual analog synth in the spirit of late-90s analog modelling keyboards: two oscillators with sync, FM and ring mod, six filter types, two scenes that morph, a drawn four-track EG, arp and step sequencer. 32 warm, worn sounds: tape pads, sub basses, airy leads, arps.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1-1
- update to Wed Dec 30 2026-1