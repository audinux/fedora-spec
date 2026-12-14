# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer

Name: fm1-SUM-1
Version: 0.8.11
Release: 1%{?dist}
Summary: 4-channel USB audio mixer firmware with 3-band EQ, per-channel & master FX (Vocoder, Auto-Tune, Choir, Anti-Feedback, reverb, dub echo, ducker), Quick Mix scenes, chromatic tuner, USB-MIDI clock sync, plus a self-hosted browser companion over USB Ethernet, Wi-Fi, or WebMIDI.
License: MPL-2.0
URL: https://github.com/grownseed/sum-1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/sum1-0.8.11.fwsc

%description
4-channel USB audio mixer firmware with 3-band EQ, per-channel & master FX (Vocoder, Auto-Tune, Choir, Anti-Feedback, reverb, dub echo, ducker), Quick Mix scenes, chromatic tuner, USB-MIDI clock sync, plus a self-hosted browser companion over USB Ethernet, Wi-Fi, or WebMIDI.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Mon Dec 14 2026 Yann Collette <ycollette.nospam@free.fr> - 0.8.11-1
- update to Mon Dec 14 2026-1