# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-SEED.webp

Name: fm1-SEED
Version: 0.09
Release: 1%{?dist}
Summary: A number is a song: a billion of them, over 10,000 years of music. Dial one, press REC: it composes a dance track, 64 kinds from deep house to IDM. Write a loop or arpeggio on top, switch 9 tracks, stop it like a record, 16 slots, MIDI sync. Scan its QR code: the web renders up to 9 stereo stems.
License: MIT
URL: https://github.com/ascorbin/seed
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/seed-0.09.fwsc

%description
A number is a song: a billion of them, over 10,000 years of music. Dial one, press REC: it composes a dance track, 64 kinds from deep house to IDM. Write a loop or arpeggio on top, switch 9 tracks, stop it like a record, 16 slots, MIDI sync. Scan its QR code: the web renders up to 9 stereo stems.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Fri Jan 01 2027 Yann Collette <ycollette.nospam@free.fr> - 0.09-1
- update to Fri Jan 01 2027-1