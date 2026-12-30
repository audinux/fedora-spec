# Status: active
# Tag: Firmware, Chords
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-mvane_yard.webp

Name: fm1-mvane_yard
Version: 0.20
Release: 1%{?dist}
Summary: Chords from any of 4096 pitch-class sets, qualities latched on the black keys as on Coral Flower; always recording, so a phrase becomes a recording after the fact, to loop, overdub and move to any scale; an arpeggiator with rhythms; expressive sounds, its own light synth, Vane's reed model…
License: GPL-3.0
URL: https://github.com/Enkerli/mvane-yard
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/mvaneyard-0.20.fwsc

%description
Chords from any of 4096 pitch-class sets, qualities latched on the black keys as on Coral Flower; always recording, so a phrase becomes a recording after the fact, to loop, overdub and move to any scale; an arpeggiator with rhythms; expressive sounds, its own light synth, Vane's reed model…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.20-1
- update to Wed Dec 30 2026-1