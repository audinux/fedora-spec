# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-FM-1_Again.png

Name: fm1-FM-1_Again
Version: 1.0.7
Release: 1%{?dist}
Summary: NEW! Plays via Wi-Fi to Ableton Note! Warm, rhythmic electronic music on the FM-1. Eight garage and house grooves with chords pumping under the kick; electric piano, sung syllables or your own chopped sample on the keys; pads for stutters and tape stops; ARP builds and drops. A black and white…
License: GPL-3.0
URL: https://github.com/PolarPatch/FM-1-Again
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fm1again-1.0.7.fwsc

%description
NEW! Plays via Wi-Fi to Ableton Note! Warm, rhythmic electronic music on the FM-1. Eight garage and house grooves with chords pumping under the kick; electric piano, sung syllables or your own chopped sample on the keys; pads for stutters and tape stops; ARP builds and drops. A black and white…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.7-1
- update to Wed Dec 30 2026-1