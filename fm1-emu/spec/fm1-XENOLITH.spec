# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-XENOLITH.webp

Name: fm1-XENOLITH
Version: 1.0
Release: 1%{?dist}
Summary: An experimental mono-track FM cell synthesizer with programmable oscillator routing, modulation, sequencing, a vintage circuit-derived filter, VCA, wavefolding, digital fidelity reduction and reverb. A load engine models physical voltage sag and progressively shrinks resource usage under stress.
License: GPL-3.0
URL: https://github.com/CaptainChronosis/XENOLITH
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/xenolith-1.0+3cf3093b.fwsc

%description
An experimental mono-track FM cell synthesizer with programmable oscillator routing, modulation, sequencing, a vintage circuit-derived filter, VCA, wavefolding, digital fidelity reduction and reverb. A load engine models physical voltage sag and progressively shrinks resource usage under stress.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0-1
- update to Wed Dec 30 2026-1