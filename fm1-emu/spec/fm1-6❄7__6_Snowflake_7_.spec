# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer

Name: fm1-6❄7__6_Snowflake_7_
Version: 0.2-beta
Release: 1%{?dist}
Summary: Every song is a snow crystal. Set the weather, watch a six-armed flake grow on screen, then hear it, one section per arm. Six forms in four scales, weather effects, moves to play over it, and seven-character flake codes to share. A browser studio runs the same code.
License: GPL-3.0
URL: https://github.com/sfrey/6snowflake7
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/67-0.2-beta.fwsc

%description
Every song is a snow crystal. Set the weather, watch a six-armed flake grow on screen, then hear it, one section per arm. Six forms in four scales, weather effects, moves to play over it, and seven-character flake codes to share. A browser studio runs the same code.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Mon Dec 14 2026 Yann Collette <ycollette.nospam@free.fr> - 0.2-beta-1
- update to Mon Dec 14 2026-1