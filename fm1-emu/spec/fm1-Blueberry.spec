# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer

Name: fm1-Blueberry
Version: 0.1.6
Release: 1%{?dist}
Summary: An eight-track groovebox for the M-VAVE FM-1 with wavetable and Glass instruments, sampled drum kits, an 11-section sequencer, parameter locks, live section jumps and Punch In FX. Monitor all eight tracks on the oscilloscope.
License: GPL-3.0
URL: https://github.com/Jonathon-S/FM1-Blueberry
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/blueberry-0.1.6.fwsc

%description
An eight-track groovebox for the M-VAVE FM-1 with wavetable and Glass instruments, sampled drum kits, an 11-section sequencer, parameter locks, live section jumps and Punch In FX. Monitor all eight tracks on the oscilloscope.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Tue Dec 22 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.6-1
- update to Tue Dec 22 2026-1