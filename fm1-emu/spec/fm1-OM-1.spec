# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# fm1-OM-1.webp

Name: fm1-OM-1
Version: 0.071
Release: 1%{?dist}
Summary: Seventeen instruments, each a full-screen animated picture you play, with velocity from the FM-1's own keys. ACID is a spinning lemon, ORIG plays nine FM voices. Loops in layers, steps, eight song slots, arpeggiator and metronome. Made from h1 by Jake Handy.
License: MIT
URL: https://github.com/ascorbin/om-1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/om1-0.071.fwsc

%description
Seventeen instruments, each a full-screen animated picture you play, with velocity from the FM-1's own keys. ACID is a spinning lemon, ORIG plays nine FM voices. Loops in layers, steps, eight song slots, arpeggiator and metronome. Made from h1 by Jake Handy.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sun Dec 27 2026 Yann Collette <ycollette.nospam@free.fr> - 0.071-1
- update to Sun Dec 27 2026-1