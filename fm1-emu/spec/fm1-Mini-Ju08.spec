# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Mini-Ju08.webp

Name: fm1-Mini-Ju08
Version: 08
Release: 1.1.00%{?dist}
Summary: A Jupiter-8 style synthesizer for the M-VAVE FM-1 (both hardware versions). Eight voices in two parts (Whole, Dual, Split or 2-Part), two VCOs per voice with sync and cross mod, HPF and 12/24 dB ladder VCF, two ADSRs, LFO, arpeggiator and polyphonic portamento, 64 patches. Chorus and 17 MFX types…
License: GPL-3.0
URL: https://github.com/eldontyrellcorp/Mini-Ju08
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/miniju08-08-1.00.fwsc

%description
A Jupiter-8 style synthesizer for the M-VAVE FM-1 (both hardware versions). Eight voices in two parts (Whole, Dual, Split or 2-Part), two VCOs per voice with sync and cross mod, HPF and 12/24 dB ladder VCF, two ADSRs, LFO, arpeggiator and polyphonic portamento, 64 patches. Chorus and 17 MFX types…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 08-1.1.00
- update to Wed Dec 30 2026-1