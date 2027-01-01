# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-TAPES.webp

Name: fm1-TAPES
Version: 2.0
Release: 1%{?dist}
Summary: An ambient tape loop machine. Four loops of up to 16 steps, each with its own length, speed and sound, slowly drift out of phase. Sine, piano, marimba and bowed breath, plus your own samples over USB. Six effects in any order, from reverb to tape simulation, with arpeggiator, filter and LFO.
License: GPL-3.0
URL: https://github.com/breadboardmusic-ctrl/FM1-TAPE2.0
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/tapes20-2.0.fwsc

%description
An ambient tape loop machine. Four loops of up to 16 steps, each with its own length, speed and sound, slowly drift out of phase. Sine, piano, marimba and bowed breath, plus your own samples over USB. Six effects in any order, from reverb to tape simulation, with arpeggiator, filter and LFO.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Fri Jan 01 2027 Yann Collette <ycollette.nospam@free.fr> - 2.0-1
- update to Fri Jan 01 2027-1