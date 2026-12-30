# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-GUP.webp

Name: fm1-GUP
Version: 1.1.1
Release: 1%{?dist}
Summary: Eight instruments, eight or nine variations each, every one with its own animated picture. HOME bends it all like tape. POCKET is eight tiny machines, a fan's nod to Teenage Engineering's Pocket Operators (not affiliated). Loop recorder, sequencer, arpeggiator. Built on h1 by Jake Handy.
License: MIT
URL: https://github.com/KMVWILHELM/gup
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/gup-1.1.1.fwsc

%description
Eight instruments, eight or nine variations each, every one with its own animated picture. HOME bends it all like tape. POCKET is eight tiny machines, a fan's nod to Teenage Engineering's Pocket Operators (not affiliated). Loop recorder, sequencer, arpeggiator. Built on h1 by Jake Handy.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1.1-1
- update to Wed Dec 30 2026-1