# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-POLY5.webp

Name: fm1-POLY5
Version: 1.4
Release: 1%{?dist}
Summary: Five synths in one. Every note you play goes to the next synth, or to a random one. Lofi and melodic, with worn tape, wow and flutter. 24 patches, each with its own sequence, an arpeggiator, a step sequencer and eight master effects. One button rolls five new sounds.
License: GPL-3.0
URL: https://github.com/questron5000/poly5
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/poly5-1.4.fwsc

%description
Five synths in one. Every note you play goes to the next synth, or to a random one. Lofi and melodic, with worn tape, wow and flutter. 24 patches, each with its own sequence, an arpeggiator, a step sequencer and eight master effects. One button rolls five new sounds.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.4-1
- update to Wed Dec 30 2026-1