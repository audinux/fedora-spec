# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-SY1.png

Name: fm1-SY1
Version: 1.0.0
Release: 1%{?dist}
Summary: A clone of the legendary Synth1 VST. One synth, bitimbral or quad-timbral, with the sounds split left and right for devices like the Circuit Tracks. 256 sounds on the device, 3,000+ in the Patch Manager, 20,000+ Synth1 sounds to find online.
License: MIT
URL: https://github.com/fenderberg/fm1-sy1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/sy1-1.0.0.fwsc

%description
A clone of the legendary Synth1 VST. One synth, bitimbral or quad-timbral, with the sounds split left and right for devices like the Circuit Tracks. 256 sounds on the device, 3,000+ in the Patch Manager, 20,000+ Synth1 sounds to find online.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.0-1
- update to Wed Dec 30 2026-1