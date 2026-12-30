# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-DRILL-16.webp

Name: fm1-DRILL-16
Version: 2.0.0
Release: 1%{?dist}
Summary: Dual-core 16-oscillator algorithmic industrial drone workstation with 20 cluster algorithms, MS-20 filter, 4-tap Clouds granular processor, and TRS/USB MIDI clock sync.
License: MPL-2.0
URL: https://github.com/Doriru-Music/FM1-DRILL16
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/drilldrone-2.0.0.fwsc

%description
Dual-core 16-oscillator algorithmic industrial drone workstation with 20 cluster algorithms, MS-20 filter, 4-tap Clouds granular processor, and TRS/USB MIDI clock sync.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 2.0.0-1
- update to Wed Dec 30 2026-1