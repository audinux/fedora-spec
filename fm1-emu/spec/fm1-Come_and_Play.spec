# Status: active
# Tag: Firmware, Drum
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Come_and_Play.webp

Name: fm1-Come_and_Play
Version: 2.6
Release: 1%{?dist}
Summary: A generative drum machine that writes the beat for you. Pick a style, set how busy it is, and it plays six instruments (kick, snare, clap, hats, toms, percussion) that change from bar to bar. You steer it with a handful of knobs and keys rather than programming steps.
License: GPL-3.0
URL: https://github.com/FranPeeeee/come-and-play-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/comeandplay-2.6.fwsc

%description
A generative drum machine that writes the beat for you. Pick a style, set how busy it is, and it plays six instruments (kick, snare, clap, hats, toms, percussion) that change from bar to bar. You steer it with a handful of knobs and keys rather than programming steps.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 2.6-1
- update to Wed Dec 30 2026-1