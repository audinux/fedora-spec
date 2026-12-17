# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer

Name: fm1-Golana
Version: 1.3
Release: 1%{?dist}
Summary: One analog-style synth laid out like the classic microKORG, with a screen that draws the sound.
License: GPL-3.0
URL: https://github.com/Gadlele/Golana
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/golana-1.3.fwsc

%description
One analog-style synth laid out like the classic microKORG, with a screen that draws the sound.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3-1
- update to Thu Dec 17 2026-1