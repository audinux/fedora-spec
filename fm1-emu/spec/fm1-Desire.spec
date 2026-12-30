# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Desire.webp

Name: fm1-Desire
Version: 0.18.0
Release: 1%{?dist}
Summary: Twenty-one instruments, each a full-screen animated picture you play, after Caroline Polachek, Magdalena Bay and nine more artists. The knobs shape the sound and the picture together. Loop recorder, step sequencer, arpeggiator and three pages of effects. A fork of h1 by Jake Handy.
License: MIT
URL: https://github.com/YugenDev/desire
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/desire-0.18.0.fwsc

%description
Twenty-one instruments, each a full-screen animated picture you play, after Caroline Polachek, Magdalena Bay and nine more artists. The knobs shape the sound and the picture together. Loop recorder, step sequencer, arpeggiator and three pages of effects. A fork of h1 by Jake Handy.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.18.0-1
- update to Wed Dec 30 2026-1