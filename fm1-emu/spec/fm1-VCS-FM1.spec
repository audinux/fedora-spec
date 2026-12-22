# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# fm1-VCS-FM1.webp

Name: fm1-VCS-FM1
Version: 1.5.1
Release: 1%{?dist}
Summary: [FINAL RELEASE v1.5.1] VCS3-inspired synthesizer firmware for the M-WAVE FM-1 featuring a modulation matrix and virtual joystick control. Compatible with both Puya and UC25HQ80 flash chips.
License: MIT
URL: https://github.com/DanielB2810/VCS-FM1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/vcsfm1-1.5.1.fwsc

%description
[FINAL RELEASE v1.5.1] VCS3-inspired synthesizer firmware for the M-WAVE FM-1 featuring a modulation matrix and virtual joystick control. Compatible with both Puya and UC25HQ80 flash chips.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Tue Dec 22 2026 Yann Collette <ycollette.nospam@free.fr> - 1.5.1-1
- update to Tue Dec 22 2026-1