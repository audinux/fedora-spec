# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-BA-55.webp

Name: fm1-BA-55
Version: 1.0
Release: 1%{?dist}
Summary: A bassline after the Erica Synths DB-01, with only what the DB-01 has: one VCO with sub and noise, BBD detune, overdrive, a Polivoks-style LP/BP filter, a drone-capable VCA, an LFO with 10 shapes, and its 64-step sequencer with accent, slide, mod track, pitch envelope and probability per step…
License: MPL-2.0
URL: https://github.com/swtdr34mz-afk/BA-55
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/ba55-1.0.fwsc

%description
A bassline after the Erica Synths DB-01, with only what the DB-01 has: one VCO with sub and noise, BBD detune, overdrive, a Polivoks-style LP/BP filter, a drone-capable VCA, an LFO with 10 shapes, and its 64-step sequencer with accent, slide, mod track, pitch envelope and probability per step…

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