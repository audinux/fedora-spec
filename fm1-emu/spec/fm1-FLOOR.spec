# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-FLOOR.webp

Name: fm1-FLOOR
Version: 0.1
Release: 1%{?dist}
Summary: The rest of a dance track, played over MIDI: kick, rolling bass, seven drums, a six-note pad and pluck, risers, a reverb, a tempo echo and the pump under the kick. A part a channel, every control a MIDI controller.
License: MPL-2.0
URL: https://github.com/alextrzyna/fm1-floor
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/floor-0.1.fwsc

%description
The rest of a dance track, played over MIDI: kick, rolling bass, seven drums, a six-note pad and pluck, risers, a reverb, a tempo echo and the pump under the kick. A part a channel, every control a MIDI controller.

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