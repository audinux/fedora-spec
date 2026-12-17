# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer

Name: fm1-Modular-1
Version: 1.0.3
Release: 1%{?dist}
Summary: A patchable synth after the Nord Modular: build patches from modules and cables in a browser editor, send them over USB, switch patches and modules on the device, tweak them with the knobs and play them through a scale arpeggiator.
License: GPL-3.0
URL: https://github.com/wiggismodular/modular-1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/modular1-1.0.3.fwsc

%description
A patchable synth after the Nord Modular: build patches from modules and cables in a browser editor, send them over USB, switch patches and modules on the device, tweak them with the knobs and play them through a scale arpeggiator.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.3-1
- update to Thu Dec 17 2026-1