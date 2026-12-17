# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer

Name: fm1-FM-1_SID
Version: 0.3
Release: 1%{?dist}
Summary: C64 music on the FM-1 and SMK-37: a 6510 runs each tune's own code and reSID plays it, PSID and RSID. A GoatTracker 2 editor on the device itself, with 14 ready-made sounds and copy and paste, ten GT2 example songs, a SID synth with a sequencer, effects, pitch and mod wheels, and keys that play…
License: GPL-3.0
URL: https://github.com/joakimeriksson/fm1-sid
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fm1sid-0.3.fwsc

%description
C64 music on the FM-1 and SMK-37: a 6510 runs each tune's own code and reSID plays it, PSID and RSID. A GoatTracker 2 editor on the device itself, with 14 ready-made sounds and copy and paste, ten GT2 example songs, a SID synth with a sequencer, effects, pitch and mod wheels, and keys that play…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 0.3-1
- update to Thu Dec 17 2026-1