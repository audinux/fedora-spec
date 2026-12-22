# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# fm1-ROCK-1.webp

Name: fm1-ROCK-1
Version: 0.9.0
Release: 1%{?dist}
Summary: Play along with 220 pieces in 22 rock styles. Shape the band with K3, trade fours or loop a guitar solo. Choose six meters and follow the chord chart through an 80-bar song with a genre-specific ending.
License: GPL-3.0
URL: https://github.com/youlsaion/ROCK-1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/rock1-0.9.0.fwsc

%description
Play along with 220 pieces in 22 rock styles. Shape the band with K3, trade fours or loop a guitar solo. Choose six meters and follow the chord chart through an 80-bar song with a genre-specific ending.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Tue Dec 22 2026 Yann Collette <ycollette.nospam@free.fr> - 0.9.0-1
- update to Tue Dec 22 2026-1