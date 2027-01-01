# Status: active
# Tag: Firmware, Chords
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-NexChord_FM1.webp

Name: fm1-NexChord_FM1
Version: 1.2.1
Release: 1%{?dist}
Summary: A pocket chord machine. Seven keys play the chords of your key, the rest are strings and drums, and one button rolls a whole new song idea. 118 synthesised sounds, 6 drum kits, effects, a step sequencer and 16 song slots.
License: MIT
URL: https://github.com/AnantakSingh/NexChord-FM1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/nexchordfm1-1.2.1.fwsc

%description
A pocket chord machine. Seven keys play the chords of your key, the rest are strings and drums, and one button rolls a whole new song idea. 118 synthesised sounds, 6 drum kits, effects, a step sequencer and 16 song slots.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Fri Jan 01 2027 Yann Collette <ycollette.nospam@free.fr> - 1.2.1-1
- update to Fri Jan 01 2027-1