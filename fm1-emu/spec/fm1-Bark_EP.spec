# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Bark_EP.webp

Name: fm1-Bark_EP
Version: 20261206.0
Release: 1%{?dist}
Summary: Bark EP: a physically modeled electric piano (Rhodes and Wurlitzer 140B and 200A), vibraphone, and marimba with calibrated bark, studio stereo FX, 6-point velocity curve editor, black-key velocity offset, arpeggiator, sequencer, and 31 factory presets. No samples.
License: GPL-3.0
URL: https://github.com/areichow/bark-ep
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/barkep-20261206.0.fwsc

%description
Bark EP: a physically modeled electric piano (Rhodes and Wurlitzer 140B and 200A), vibraphone, and marimba with calibrated bark, studio stereo FX, 6-point velocity curve editor, black-key velocity offset, arpeggiator, sequencer, and 31 factory presets. No samples.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 20261206.0-1
- update to Wed Dec 30 2026-1