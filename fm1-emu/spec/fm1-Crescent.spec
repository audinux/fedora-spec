# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Crescent.webp

Name: fm1-Crescent
Version: 2.2.0
Release: 1%{?dist}
Summary: OP-1 and Elektron-inspired poly synth with custom live visuals & Large UI mode: original engines Riftia (exotic-tuning additive), Dryads & Tryads (coupled overdriven resonators, osc + FX), Rains (5-material droplet synth), Sap (5-mode botanical phase/chorus FX), Costeria (bacterial-colony…
License: MPL-2.0
URL: https://github.com/dr-saff/crescent
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/crescent-2.2.0.fwsc

%description
OP-1 and Elektron-inspired poly synth with custom live visuals & Large UI mode: original engines Riftia (exotic-tuning additive), Dryads & Tryads (coupled overdriven resonators, osc + FX), Rains (5-material droplet synth), Sap (5-mode botanical phase/chorus FX), Costeria (bacterial-colony…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 2.2.0-1
- update to Wed Dec 30 2026-1