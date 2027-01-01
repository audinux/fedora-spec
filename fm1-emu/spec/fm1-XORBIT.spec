# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-XORBIT.webp

Name: fm1-XORBIT
Version: 1.0.1
Release: 1%{?dist}
Summary: Bytebeat synth for the FM-1: play math codes on the keys, jam live with tricks, chop up songs. Type your own codes, run dollchan songs. Sequencer, live REC, step-by-step lessons, color visuals that move with the sound. 30+ presets, arpeggiator, envelope and drift.
License: GPL-3.0
URL: https://github.com/soggywaffleplate/xorbit
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/xorbit-1.0.1.fwsc

%description
Bytebeat synth for the FM-1: play math codes on the keys, jam live with tricks, chop up songs. Type your own codes, run dollchan songs. Sequencer, live REC, step-by-step lessons, color visuals that move with the sound. 30+ presets, arpeggiator, envelope and drift.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Fri Jan 01 2027 Yann Collette <ycollette.nospam@free.fr> - 1.0.1-1
- update to Fri Jan 01 2027-1