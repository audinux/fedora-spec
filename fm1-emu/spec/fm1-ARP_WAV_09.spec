# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer

Name: fm1-ARP_WAV_09
Version: 1.0.9
Release: 1%{?dist}
Summary: ARP WAV is a minimalist and instinctive SynthWave FirmWare. If you like Kavinsky and John Carpenter, you’re in the right place. I disabled several keys of the Fm-1. Don’t rack your brain over functions, menus, submenus, presets. Experiment, turn the knobs, and head for the 80’s !
License: GPL-3.0
URL: https://github.com/wav0902/wav-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/arpwav09-1.0.9.fwsc

%description
ARP WAV is a minimalist and instinctive SynthWave FirmWare. If you like Kavinsky and John Carpenter, you’re in the right place. I disabled several keys of the Fm-1. Don’t rack your brain over functions, menus, submenus, presets. Experiment, turn the knobs, and head for the 80’s !

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Mon Dec 14 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.9-1
- update to Mon Dec 14 2026-1