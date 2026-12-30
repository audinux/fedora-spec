# Status: active
# Tag: Firmware, Drum
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-COLLAPSE.webp

Name: fm1-COLLAPSE
Version: 0.6.0
Release: 1%{?dist}
Summary: A physics drum machine inspired by Anukari: six instruments that are masses on springs (drum heads, snare wires, a cymbal plate, a bouncing ball, a resonator, a string), shaking each other, bouncing and drifting off the grid. MASS and CHAOS, per-instrument FM/GRAIN/FILTER, PITCH as time dilation…
License: MPL-2.0
URL: https://github.com/swtdr34mz-afk/COLLAPSE
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/collapse-0.6.0.fwsc

%description
A physics drum machine inspired by Anukari: six instruments that are masses on springs (drum heads, snare wires, a cymbal plate, a bouncing ball, a resonator, a string), shaking each other, bouncing and drifting off the grid. MASS and CHAOS, per-instrument FM/GRAIN/FILTER, PITCH as time dilation…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.6.0-1
- update to Wed Dec 30 2026-1