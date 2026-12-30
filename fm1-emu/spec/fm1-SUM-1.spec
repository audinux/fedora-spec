# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-SUM-1.webp

Name: fm1-SUM-1
Version: 0.14.1
Release: 1%{?dist}
Summary: 4-channel USB audio mixer & 4-port USB-MIDI controller with 3-band EQ, 16 FX (Vocoder, Auto-Tune, Choir, Anti-Feedback, reverb, dub echo, ducker), Quick Mix scenes, tuner, CC banks/MULTI/Hold/Layer, bidirectional BLE/USB MIDI, and a self-hosted + offline PWA web companion.
License: MPL-2.0
URL: https://github.com/grownseed/sum-1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/sum1-0.14.1.fwsc

%description
4-channel USB audio mixer & 4-port USB-MIDI controller with 3-band EQ, 16 FX (Vocoder, Auto-Tune, Choir, Anti-Feedback, reverb, dub echo, ducker), Quick Mix scenes, tuner, CC banks/MULTI/Hold/Layer, bidirectional BLE/USB MIDI, and a self-hosted + offline PWA web companion.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.14.1-1
- update to Wed Dec 30 2026-1