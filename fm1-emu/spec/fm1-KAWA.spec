# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer

Name: fm1-KAWA
Version: 0.9
Release: 1%{?dist}
Summary: A pocket tracker for chiptune and IDM: six tracks of pulse, 4-bit wave, noise, 6-operator FM, drum kits and samples. Chain patterns into songs, chop breaks, and play 64 live effects (with K-GLITCH's DESTROY and BEAT), a filter and an FX sequencer.
License: GPL-3.0
URL: https://github.com/Guizmoh/Kawa-Tracker-Fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/kawa-0.9.fwsc

%description
A pocket tracker for chiptune and IDM: six tracks of pulse, 4-bit wave, noise, 6-operator FM, drum kits and samples. Chain patterns into songs, chop breaks, and play 64 live effects (with K-GLITCH's DESTROY and BEAT), a filter and an FX sequencer.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 0.9-1
- update to Thu Dec 17 2026-1