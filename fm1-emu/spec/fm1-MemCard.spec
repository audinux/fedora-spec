# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-MemCard.webp

Name: fm1-MemCard
Version: 1.0.2
Release: 1%{?dist}
Summary: An ambient jungle machine for the FM-1: dreamy PS1-style pads, chopped breaks and synth bass. Layer pads and synthesised keys with ARP, record chord loops of up to 16 bars, add bass lines and punch-in effects, and save everything.
License: GPL-3.0
URL: https://github.com/alb-bis/MemCard
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/memcard-1.0.2.fwsc

%description
An ambient jungle machine for the FM-1: dreamy PS1-style pads, chopped breaks and synth bass. Layer pads and synthesised keys with ARP, record chord loops of up to 16 bars, add bass lines and punch-in effects, and save everything.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.2-1
- update to Wed Dec 30 2026-1