# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-FM-ATARI.webp

Name: fm1-FM-ATARI
Version: 2.2
Release: 1%{?dist}
Summary: Twenty-three original arcade games on the FM-1's knobs and keys, eighteen for one or two players: hockey, baseball, tank duels, tag and more. Or play on a BIG SCREEN: plug into a computer, tablet or phone, open a web page, and the FM-1 is the controller.
License: GPL-3.0
URL: https://github.com/saeen007/FM-ATARI
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fmatari-2.2.fwsc

%description
Twenty-three original arcade games on the FM-1's knobs and keys, eighteen for one or two players: hockey, baseball, tank duels, tag and more. Or play on a BIG SCREEN: plug into a computer, tablet or phone, open a web page, and the FM-1 is the controller.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 2.2-1
- update to Wed Dec 30 2026-1