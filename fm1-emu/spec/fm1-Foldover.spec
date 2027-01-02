# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Foldover.webp

Name: fm1-Foldover
Version: 0.86.1
Release: 1%{?dist}
Summary: A synth built on digital aliasing. Slow the clock and overtones fold back down as new ones, in tune or far out of it. Add hard sync, wavefolding, a frequency divider, bit logic and a tempo-locked freeze. 33 patches, a 16-step sequencer, arpeggiator with chord chains, echo and plate.
License: MPL-2.0
URL: https://github.com/noisywizardmodular/foldover-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/foldover-0.86.1.fwsc

%description
A synth built on digital aliasing. Slow the clock and overtones fold back down as new ones, in tune or far out of it. Add hard sync, wavefolding, a frequency divider, bit logic and a tempo-locked freeze. 33 patches, a 16-step sequencer, arpeggiator with chord chains, echo and plate.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sat Jan 02 2027 Yann Collette <ycollette.nospam@free.fr> - 0.86.1-1
- update to Sat Jan 02 2027-1