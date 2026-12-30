# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-CLMNT.webp

Name: fm1-CLMNT
Version: 1.0.5
Release: 1%{?dist}
Summary: Generative synthesizer and performance instrument with 39 pages, 64 presets, evolving sequences, polyphonic harmony, wavetable synthesis, atmospheric drones and creative effects.
License: GPL-3.0
URL: https://github.com/mordiegoam-sys/CLMNT
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/clmnt-1.0.5.fwsc

%description
Generative synthesizer and performance instrument with 39 pages, 64 presets, evolving sequences, polyphonic harmony, wavetable synthesis, atmospheric drones and creative effects.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.5-1
- update to Wed Dec 30 2026-1