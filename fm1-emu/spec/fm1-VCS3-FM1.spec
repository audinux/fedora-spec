# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-VCS3-FM1.webp

Name: fm1-VCS3-FM1
Version: 1.10.1
Release: 1%{?dist}
Summary: Synth for the M-VAVE FM-1 based on the original EMS VCS 3 schematics (digital approximation): 3 oscillators, 9x9 pin matrix, diode-ladder filter, spring reverb, joystick, ping-pong delay and 8 sound presets. Puya and UC25HQ80 compatible.
License: MIT
URL: https://github.com/DanielB2810/VCS3-FM1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/vcs3fm1-1.10.1.fwsc

%description
Synth for the M-VAVE FM-1 based on the original EMS VCS 3 schematics (digital approximation): 3 oscillators, 9x9 pin matrix, diode-ladder filter, spring reverb, joystick, ping-pong delay and 8 sound presets. Puya and UC25HQ80 compatible.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.10.1-1
- update to Wed Dec 30 2026-1