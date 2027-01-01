# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-N434.webp

Name: fm1-N434
Version: 1.10.1
Release: 1%{?dist}
Summary: Play a whole set on the FM-1: room for 20 complete songs of your own, a set list, and changes on the beat. Bass, chords, lead and drums, each on its own MIDI channel if you like, with 160 sounds and four demo songs. One web page edits it all, makes backups and exports MIDI files.
License: GPL-3.0
URL: https://github.com/n434-fm1/n434
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/n434-1.10.1.fwsc

%description
Play a whole set on the FM-1: room for 20 complete songs of your own, a set list, and changes on the beat. Bass, chords, lead and drums, each on its own MIDI channel if you like, with 160 sounds and four demo songs. One web page edits it all, makes backups and exports MIDI files.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Fri Jan 01 2027 Yann Collette <ycollette.nospam@free.fr> - 1.10.1-1
- update to Fri Jan 01 2027-1