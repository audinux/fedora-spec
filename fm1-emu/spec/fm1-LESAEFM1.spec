# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-LESAEFM1.webp

Name: fm1-LESAEFM1
Version: 0.1
Release: 1%{?dist}
Summary: West Coast-inspired experimental synthesizer featuring complex oscillators, virtual patch cables, evolving random modulation, voltage and pattern sequencers, arpeggiator, MIDI sync, Voltage Art and 32 factory presets. Open source. USB-only beta.
License: MPL-2.0
URL: https://github.com/davidrdgma/lesaefm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/lesaefm1-0.1.fwsc

%description
West Coast-inspired experimental synthesizer featuring complex oscillators, virtual patch cables, evolving random modulation, voltage and pattern sequencers, arpeggiator, MIDI sync, Voltage Art and 32 factory presets. Open source. USB-only beta.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sat Jan 02 2027 Yann Collette <ycollette.nospam@free.fr> - 0.1-1
- update to Sat Jan 02 2027-1