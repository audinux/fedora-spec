# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Alpha_DCO.webp

Name: fm1-Alpha_DCO
Version: 0.1.7
Release: 1%{?dist}
Summary: A six-voice synth inspired by Roland's Alpha Juno: pulse, saw, sub and noise into a resonant filter, multi-stage envelope and chorus. Imports Alpha Juno and MKS-50 SysEx tones. Adds 64 original patches, a four-target macro and a 16-step sequencer. Independent project, not affiliated with Roland.
License: GPL-3.0
URL: https://github.com/hexsecs/alpha-dco
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/alphadco-0.1.7.fwsc

%description
A six-voice synth inspired by Roland's Alpha Juno: pulse, saw, sub and noise into a resonant filter, multi-stage envelope and chorus. Imports Alpha Juno and MKS-50 SysEx tones. Adds 64 original patches, a four-target macro and a 16-step sequencer. Independent project, not affiliated with Roland.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.7-1
- update to Wed Dec 30 2026-1