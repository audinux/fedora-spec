# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Volna.webp

Name: fm1-Volna
Version: 1.1
Release: 1%{?dist}
Summary: A wavetable synth for the FM-1 with three oscillators per voice, two filters, a modulation matrix, two effects slots and a step arpeggiator with a pattern per patch.
License: GPL-3.0
URL: https://github.com/MaxMaximoff/volna
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/volna-1.1.fwsc

%description
A wavetable synth for the FM-1 with three oscillators per voice, two filters, a modulation matrix, two effects slots and a step arpeggiator with a pattern per patch.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1-1
- update to Wed Dec 30 2026-1