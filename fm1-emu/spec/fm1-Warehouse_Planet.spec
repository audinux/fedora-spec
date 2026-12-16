# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer

Name: fm1-Warehouse_Planet
Version: 0.1.1
Release: 1%{?dist}
Summary: A sound-exploration synth with no presets: every sound is a Pd-style circuit the dice build and you mutate, evolve and edit box by box. 18 sound groups, from glitch, acid and rave to real instruments, plus generative songs, granular, samples, live recording and 10-channel USB stems.
License: MPL-2.0
URL: https://github.com/BooleanMuse/Warehouse-Planet
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/warehouseplanet-0.1.1.fwsc

%description
A sound-exploration synth with no presets: every sound is a Pd-style circuit the dice build and you mutate, evolve and edit box by box. 18 sound groups, from glitch, acid and rave to real instruments, plus generative songs, granular, samples, live recording and 10-channel USB stems.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 16 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.1-1
- update to Wed Dec 16 2026-1