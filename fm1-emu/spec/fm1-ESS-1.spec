# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-ESS-1.webp

Name: fm1-ESS-1
Version: 2.1.0
Release: 1%{?dist}
Summary: 4-part multitimbral 1986 digital-analog synthesizer inspired by the Ensoniq ESQ-1 and SQ-80, with 48 waveforms, 6-mode arpeggiator, and 16-step poly sequencer.
License: MPL-2.0
URL: https://github.com/Doriru-Music/FM1-ESS1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/ess1-2.1.0.fwsc

%description
4-part multitimbral 1986 digital-analog synthesizer inspired by the Ensoniq ESQ-1 and SQ-80, with 48 waveforms, 6-mode arpeggiator, and 16-step poly sequencer.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 2.1.0-1
- update to Wed Dec 30 2026-1