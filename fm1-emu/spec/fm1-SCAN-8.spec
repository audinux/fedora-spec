# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-SCAN-8.webp

Name: fm1-SCAN-8
Version: 1.3.1
Release: 1%{?dist}
Summary: One synth, after the PPG Wave 2.2: eight voices of two 8-bit wavetable oscillators on the original's 184 kHz clock, straight envelopes, an SSM 2044 type ladder filter, and its codes and 0-63 numbers on the screen. 38 tables, 64 sounds, twenty of them set after recordings of a real PPG Wave…
License: MPL-2.0
URL: https://github.com/fresh10160-png/wave8
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/scan8-1.3.1.fwsc

%description
One synth, after the PPG Wave 2.2: eight voices of two 8-bit wavetable oscillators on the original's 184 kHz clock, straight envelopes, an SSM 2044 type ladder filter, and its codes and 0-63 numbers on the screen. 38 tables, 64 sounds, twenty of them set after recordings of a real PPG Wave…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.1-1
- update to Wed Dec 30 2026-1