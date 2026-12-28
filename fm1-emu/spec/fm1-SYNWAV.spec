# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# fm1-SYNWAV.webp

Name: fm1-SYNWAV
Version: 0.23
Release: 1%{?dist}
Summary: A game for two or three FM-1s, linked directly over Wi-Fi. Hold a key and an energy ball climbs your screen and lands on the other player's; let go and it bursts. The waveform and ADSR you set shape its sound and trail. With one FM-1, you play against the computer.
License: GPL-3.0
URL: https://github.com/PSW5/synwav
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/synwav-0.23.fwsc

%description
A game for two or three FM-1s, linked directly over Wi-Fi. Hold a key and an energy ball climbs your screen and lands on the other player's; let go and it bursts. The waveform and ADSR you set shape its sound and trail. With one FM-1, you play against the computer.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Mon Dec 28 2026 Yann Collette <ycollette.nospam@free.fr> - 0.23-1
- update to Mon Dec 28 2026-1