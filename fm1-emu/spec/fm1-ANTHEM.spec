# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-ANTHEM.webp

Name: fm1-ANTHEM
Version: 0.1
Release: 1%{?dist}
Summary: One supersaw voice with the whole FM-1 behind it: four layers of free-running saws, a driven filter, a trance gate, a tempo delay and a large reverb. Six pages of knobs, fourteen sounds, every control a MIDI controller.
License: MPL-2.0
URL: https://github.com/alextrzyna/fm1-anthem
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/anthem-0.1.fwsc

%description
One supersaw voice with the whole FM-1 behind it: four layers of free-running saws, a driven filter, a trance gate, a tempo delay and a large reverb. Six pages of knobs, fourteen sounds, every control a MIDI controller.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1-1
- update to Wed Dec 30 2026-1