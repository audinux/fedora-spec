# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# fm1-Camel_Groove.webp

Name: fm1-Camel_Groove
Version: 0.2.67
Release: 1.beta%{?dist}
Summary: 0.2.67-beta: intro/ending edition — every generated track runs the full 4 bars (64 steps; 72 zeibekiko) with a longer melody arc; INTRO/THEME/ANSWER/ENDING (techno/breakbeat INTRO/BUILD/DROP/BREAK) differ every time in all three genres, the hybrid reading the build and answering gradually…
License: GPL-3.0
URL: https://github.com/JiannisCamel/camel-groove
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/camelgroove-0.2.67-beta.fwsc

%description
0.2.67-beta: intro/ending edition — every generated track runs the full 4 bars (64 steps; 72 zeibekiko) with a longer melody arc; INTRO/THEME/ANSWER/ENDING (techno/breakbeat INTRO/BUILD/DROP/BREAK) differ every time in all three genres, the hybrid reading the build and answering gradually…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Tue Dec 22 2026 Yann Collette <ycollette.nospam@free.fr> - 0.2.67-1.beta
- update to Tue Dec 22 2026-1