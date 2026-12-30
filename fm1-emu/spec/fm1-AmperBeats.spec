# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-AmperBeats.png

Name: fm1-AmperBeats
Version: 1.0.1
Release: 1%{?dist}
Summary: An 8-track sample groovebox inspired by the Elektron Digitakt: 16 steps with parameter locks, trig conditions, retrigs, per-track lengths and swing. Filter, envelopes and LFO per track, delay, reverb, compressor. Own samples via a web tool. Needs Google Chrome: Firefox and Safari do not work.
License: MPL-2.0
URL: https://github.com/Zedehzedeh/AmperBeats
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/amperbeats-1.0.1.fwsc

%description
An 8-track sample groovebox inspired by the Elektron Digitakt: 16 steps with parameter locks, trig conditions, retrigs, per-track lengths and swing. Filter, envelopes and LFO per track, delay, reverb, compressor. Own samples via a web tool. Needs Google Chrome: Firefox and Safari do not work.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.1-1
- update to Wed Dec 30 2026-1