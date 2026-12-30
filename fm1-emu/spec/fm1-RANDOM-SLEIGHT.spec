# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-RANDOM-SLEIGHT.webp

Name: fm1-RANDOM-SLEIGHT
Version: 0.2
Release: 1%{?dist}
Summary: A self-playing random instrument. Eight random channels loop, evolve or lock, like a Random8 inside the FM-1, and play a dark drone, bass, FM lead, noise hats and kick through a runaway feedback delay, reverb and bit crusher. Each channel is a glowing polygon on screen: constellation or orbits.
License: GPL-3.0
URL: https://github.com/salamattder/random-sleight
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/randomsleight-0.2.fwsc

%description
A self-playing random instrument. Eight random channels loop, evolve or lock, like a Random8 inside the FM-1, and play a dark drone, bass, FM lead, noise hats and kick through a runaway feedback delay, reverb and bit crusher. Each channel is a glowing polygon on screen: constellation or orbits.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.2-1
- update to Wed Dec 30 2026-1