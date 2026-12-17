# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer

Name: fm1-BEETLE_BLUE
Version: 1.4.0
Release: 1%{?dist}
Summary: BEETLE BLUE turns your M-VAVE FM1 into a six-lane drum tracker. Build beats with BEETLE and MONOLITH kits, design custom drums, arrange songs, and perform setlists with Live Mode and hands-on effects.
License: GPL-3.0
URL: https://github.com/SikkenWorks/BEETLE-BLUE
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/beetleblue-1.4.0.fwsc

%description
BEETLE BLUE turns your M-VAVE FM1 into a six-lane drum tracker. Build beats with BEETLE and MONOLITH kits, design custom drums, arrange songs, and perform setlists with Live Mode and hands-on effects.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 1.4.0-1
- update to Thu Dec 17 2026-1