# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# fm1-ROCK-1.webp

Name: fm1-ROCK-1
Version: 0.7.2
Release: 1%{?dist}
Summary: Play along with drums, bass and keys in 220 pieces across 22 rock styles. Follow the live chord chart, cue six sections on the next bar or let Song Mode play a 64-bar arrangement from Intro to Outro.
License: GPL-3.0
URL: https://github.com/youlsaion/ROCK-1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/rock1-0.7.2.fwsc

%description
Play along with drums, bass and keys in 220 pieces across 22 rock styles. Follow the live chord chart, cue six sections on the next bar or let Song Mode play a 64-bar arrangement from Intro to Outro.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Mon Dec 21 2026 Yann Collette <ycollette.nospam@free.fr> - 0.7.2-1
- update to Mon Dec 21 2026-1