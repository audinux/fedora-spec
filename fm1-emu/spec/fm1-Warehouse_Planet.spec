# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Warehouse_Planet.webp

Name: fm1-Warehouse_Planet
Version: 0.2.3
Release: 1%{?dist}
Summary: A sound-exploration synth with no presets: every sound is a Pd-style circuit the dice build and you mutate, evolve and edit box by box. 19 sound groups, from glitch, acid and rave to stochastic sounds and real instruments, random Pd FX circuits on every channel, plus generative songs, granular…
License: MPL-2.0
URL: https://github.com/BooleanMuse/Warehouse-Planet
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/warehouseplanet-0.2.3.fwsc

%description
A sound-exploration synth with no presets: every sound is a Pd-style circuit the dice build and you mutate, evolve and edit box by box. 19 sound groups, from glitch, acid and rave to stochastic sounds and real instruments, random Pd FX circuits on every channel, plus generative songs, granular…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.2.3-1
- update to Wed Dec 30 2026-1