# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# fm1-PEAK.webp

Name: fm1-PEAK
Version: 0.18.1
Release: 1%{?dist}
Summary: An eight-voice synthesizer for techno and ambient: 254 patches from pads and drones to dub chords, basses and drums, a 64-step sequencer with live recording, and two sounds at once with four notes each. Stereo USB audio goes straight into your DAW.
License: MPL-2.0
URL: https://github.com/infoarchivio01-cpu/peak-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/peak-0.18.1.fwsc

%description
An eight-voice synthesizer for techno and ambient: 254 patches from pads and drones to dub chords, basses and drums, a 64-step sequencer with live recording, and two sounds at once with four notes each. Stereo USB audio goes straight into your DAW.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sun Dec 27 2026 Yann Collette <ycollette.nospam@free.fr> - 0.18.1-1
- update to Sun Dec 27 2026-1