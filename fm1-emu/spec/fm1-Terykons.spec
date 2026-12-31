# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Terykons.webp

Name: fm1-Terykons
Version: 1.14.0
Release: 1%{?dist}
Summary: Press PLAY and techno starts: six styles inside, each with a whole song. Hold FX to mute, cut, loop and stop the beat like a tape. Then make your own: eight tracks, Plaits' engines, locks on every step, every track into your DAW over USB. On the screen a Ukrainian coal mine, its heaps growing with…
License: GPL-3.0
URL: https://github.com/gravkode/gravkode-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/terykons-1.14.0.fwsc

%description
Press PLAY and techno starts: six styles inside, each with a whole song. Hold FX to mute, cut, loop and stop the beat like a tape. Then make your own: eight tracks, Plaits' engines, locks on every step, every track into your DAW over USB. On the screen a Ukrainian coal mine, its heaps growing with…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 31 2026 Yann Collette <ycollette.nospam@free.fr> - 1.14.0-1
- update to Thu Dec 31 2026-1