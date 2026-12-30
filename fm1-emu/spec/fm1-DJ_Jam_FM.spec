# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-DJ_Jam_FM.webp

Name: fm1-DJ_Jam_FM
Version: 1.3.10
Release: 1.beta%{?dist}
Summary: USB/SD MP3 DJ deck for FM-1: waveform, automatic BPM, hot cues, pitch, loops, Wi-Fi JAM and opt-in wireless crossfader. Fork of Element 83 FM1-DJ3000. Branded 1.3.10 beta tested on Puya hardware; read the guide.
License: MPL-2.0
URL: https://github.com/SonicAirPollution/DJ-Jam-FM
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/djjamfm-1.3.10-beta.fwsc

%description
USB/SD MP3 DJ deck for FM-1: waveform, automatic BPM, hot cues, pitch, loops, Wi-Fi JAM and opt-in wireless crossfader. Fork of Element 83 FM1-DJ3000. Branded 1.3.10 beta tested on Puya hardware; read the guide.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-1.beta
- update to Wed Dec 30 2026-1